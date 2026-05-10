import os
import csv
import json
import time
import pandas as pd
from tqdm import tqdm
from util import log, send_req, bv_to_oid, get_w_rid, clean_text

# 常量定义
API_URL = "https://api.bilibili.com/x/v2/reply/wbi/main"
MAX_PAGES_PER_VIDEO = 30


def fetch_comments_page(oid, offset=""):
    """获取单页评论数据"""
    timestamp = int(time.time())
    pagination_str = '{"offset": %s}' % offset
    w_rid = get_w_rid(date=timestamp, NextPage=pagination_str, oid=oid)
    
    params = {
        "oid": oid,
        "type": "1",
        "mode": "2",
        "pagination_str": pagination_str,
        "plat": "1",
        "web_location": "1315875",
        "w_rid": w_rid,
        "wts": timestamp,
    }
    
    response = send_req(url=API_URL, params=params)
    data = response.json()
    
    # 提取评论信息
    comments = [
        {
            "uid": reply["member"]["mid"],
            "name": reply["member"]["uname"],
            "avatar": reply["member"]["avatar"],
            "comment": clean_text(reply["content"]["message"]),
        }
        for reply in data["data"]["replies"]
    ]
    
    # 获取下一页偏移量
    next_offset = data['data']['cursor']['pagination_reply'].get('next_offset')
    
    return comments, json.dumps(next_offset) if next_offset else None


def crawl_video_comments(oid, output_file):
    """爬取单个视频的所有评论"""
    all_comments = []
    offset = '""'
    
    for _ in tqdm(range(MAX_PAGES_PER_VIDEO), desc=f'Video {oid}'):
        if offset is None:
            break
            
        try:
            comments, offset = fetch_comments_page(oid, offset)
            all_comments.extend(comments)
        except Exception as e:
            log.error(f"Error fetching page: {e}")
            break
    
    # 批量写入CSV
    if all_comments:
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['uid', 'name', 'avatar', 'comment'])
            writer.writeheader()
            writer.writerows(all_comments)
    
    return len(all_comments)


def main():
    """主函数"""
    save_dir = './result_comment'
    os.makedirs(save_dir, exist_ok=True)
    
    df = pd.read_csv('./video_list.csv')
    
    for _, row in df.iterrows():
        video_title = row['video_title']
        video_bv = row['video_bv']
        
        oid = bv_to_oid(video_bv)
        output_file = f'./{save_dir}/{video_title}.csv'

        comment_count = crawl_video_comments(oid, output_file)
        log.success(f"Collected {comment_count} comments.")


if __name__ == "__main__":
    main()