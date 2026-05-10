import os
import glob
import pandas as pd

from tqdm import tqdm

from util import log, send_req


def download_all_avatars():
    """提取并下载所有头像"""
    save_dir = './result_avatar'
    os.makedirs(save_dir, exist_ok=True)

    all_files = glob.glob('./result_comment/*.csv')
    
    # 收集所有avatar URL
    all_avatars = []
    for file in all_files:
        try:
            df = pd.read_csv(file, usecols=['avatar'])
            all_avatars.extend(df['avatar'].dropna().unique())
        except Exception as e:
            log.error(f"Error with {file}: {e}")
    
    # 去重
    unique_avatars = list(set(all_avatars))
    log.info(f"Total unique avatars: {len(unique_avatars)}")
    
    # 下载头像
    for i, url in tqdm(enumerate(unique_avatars), desc="Downloading avatars", total=len(unique_avatars)):
        try:
            resp = send_req(url)
            content = resp.content
            
            with open(os.path.join(save_dir, f"{i+1}.png"), 'wb') as f:
                f.write(content)

        except Exception as e:
            log.error(f"Failed to download {url}: {e}")
    
    log.success("Download complete!")


if __name__ == "__main__":
    download_all_avatars()