import os
import glob
import pandas as pd

from util import log


def merge_all_names():
    """快速整合所有CSV文件的name列"""
    save_dir = './result_name'
    os.makedirs(save_dir, exist_ok=True)

    all_files = glob.glob('./result_comment/*.csv')
    
    # 合并所有name
    all_names = []
    for file in all_files:
        try:
            df = pd.read_csv(file, usecols=['name'])
            all_names.extend(df['name'].unique())
        except Exception as e:
            log.error(f"Error with {file}: {e}")
    
    unique_names = pd.DataFrame({'name': list(set(all_names))})
    unique_names.to_csv(f'./{save_dir}/name.csv', index=False, encoding='utf-8')
    
    log.success(f"Total unique names: {len(unique_names)}")


if __name__ == "__main__":
    merge_all_names()