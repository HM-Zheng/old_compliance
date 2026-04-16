import os
import logging
import  warnings
import datetime
import random
from categoryanalysis import fun
from hunyuan2 import apifun
from MySQL import mydb
base_dir=f'/home/kemove/nas/'
#base_dir=r'D:\pyprogram\pythonProject'
# 忽略所有的warning警告
warnings.filterwarnings('ignore', category=UserWarning)
# 1、设置全局的日志格式和级别
logging.basicConfig(format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
                    datefmt='%m/%d/%Y %H:%M:%S',
                    level=logging.INFO)
logger = logging.getLogger(__name__)
filename=datetime.datetime.now().strftime('%Y%m%d%H%M%S')+str(random.randint(0,1000))
file_handler = logging.FileHandler(f'{filename}.log')
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(
    logging.Formatter('%(asctime)s - %(levelname)s - %(name)s - %(message)s', '%m/%d/%Y %H:%M:%S'))
logger.addHandler(file_handler)
def get_all_file_paths(directory):
    # 创建一个空列表来存储所有文件的绝对路径
    file_paths = []
    root_dirs=[]

    # 使用os.walk遍历目录
    for root, dirs, files in os.walk(directory):
        for file in files:
            # 构建文件的绝对路径，并添加到列表中
            file_path = os.path.abspath(os.path.join(root, file))
            file_paths.append(file_path)
            root_dirs.append(os.path.abspath(root))
            root_dirs=list(set(root_dirs))

    return root_dirs,file_paths
# 指定要遍历的目录
directory_path = f'{base_dir}/photograph'
# 获取所有文件的绝对路径
root_dirs,all_file_paths = get_all_file_paths(directory_path)
print(root_dirs,all_file_paths)

result=[]
for root in root_dirs:
    dic = {}
    for path in all_file_paths:
        if path.startswith(root):
            if root in dic.keys():
                dic[root].append(path)
            else:
                dic[root]=[path]
    result.append(dic)
import re
import uuid
# print(os.listdir(r'D:\\pyprogram\\pythonProject'))
# print(os.walk(r'D:\\pyprogram\\pythonProject'))
secdir=[]
for file in os.listdir(directory_path):
    date_pattern=r'--\d{4}-\d{2}-\d{2}$'
    match = re.search(date_pattern, file)
    #print(match.end())
    if match and file.endswith(match.group(0)):
        print(file)
    secdir.append(file)



print('1',result)
def multi(i):
    # for i in result:
    #     print('1',i.keys())
    for j in secdir:
        if j in list(i.keys())[0]:
            zbrq=j[-10:]
            zbjmc=j[:-12]
            date_pattern = r'--\d{4}-\d{2}-\d{2}'
            match = re.search(date_pattern, list(i.keys())[0])
            print(os.path.join(directory_path,j))
            content=list(i.keys())[0][match.end()+1:]
            try:
                type=fun(content).replace('商品类别：','').replace('。','')
                result=apifun(list(i.values())[0],type,logger)
                sql="""update t_zbcp_info set category='%s' where zbrq='%s' and zbjmc='%s' and title='%s'"""%(type,zbrq,zbjmc,content)
                mydb.update(sql)
                print(sql)
                if not  result.startswith('{'):
                    logger.error(f'{zbrq}-{zbjmc}-{content}')
                sql="""insert into t_image_aifx(id,zbjmc,zbrq,title,aifx,category) values(%s,%s,%s,%s,%s,%s)"""
                mydb.insert(sql,(uuid.uuid4(),zbjmc,zbrq,content,result,type))
            except Exception as e:
                logger.error(f'异常处理内容{content}-{zbrq}-{zbjmc}异常{e}')
from concurrent.futures import  ThreadPoolExecutor,ALL_COMPLETED,wait
if __name__=='__main__':
    resu = []
    with ThreadPoolExecutor(max_workers=5) as executor:
        for x in result:
            resu.append(executor.submit(multi, x))

    for x in resu:
        pass