import base64
import json

# with open("1748522191202.png", 'rb') as image_file:
#     encoded_image = base64.b64encode(image_file.read())
#
# with open("1744466732873.png", 'rb') as image_file2:
#     encoded_image2 = base64.b64encode(image_file2.read())
#
# with open("othercore.txt", 'r', encoding='utf-8') as a:
#     content = a.read()

import os
from openai import OpenAI

# 构造 client
client = OpenAI(
    # api_key="sk-WIHekvmHrpasuPJhSSa5Nf3d7n0uWVrT2WVcuAIubQWKAqDB", # 混元 APIKey
    # base_url="https://api.hunyuan.cloud.tencent.com/v1", # 混元 endpoint
    api_key="sk-WKqGKu8g4ScYonZsIk2EaiYDtC3eYxGAwyNLF2jnNjlBsoZB", 
    base_url="https://api.moonshot.cn/v1", 
)

# completion = client.chat.completions.create(
#     model="hunyuan-vision",
#     messages=[
#         {
#             "role": "user",
#             "content": [
#                 {
#                     "type": "text",
#                     "text": content
#                 },
#                 {
#                     "type": "image_url",
#                     "image_url": {
#                         "url": "data:image/jpeg;base64,"+encoded_image.decode('utf-8')
#                     }
#                 },
#                 {
#                     "type": "image_url",
#                     "image_url": {
#                         "url": "data:image/jpeg;base64,"+encoded_image2.decode('utf-8')
#                     }
#                 }
#             ]
#         },
#     ],
# )

def apifun(pics,type,logger):
    if type=='食品饮料类':
        with open("foodcore.txt", 'r', encoding='utf-8') as a:
            content = a.read()
    else:
        with open("othercore.txt", 'r', encoding='utf-8') as a:
            content = a.read()
    #print(content)

    messages=[
        {"role": "system", "content": content},
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "请总结图片的内容",
                }
            ]
        },
    ]

    i=1
    for x in pics:
        if not x.endswith('txt'):
            with open(x, 'rb') as image_file:
                encoded_image = base64.b64encode(image_file.read())
                messages[1]['content'].append(dict(type='image_url',image_url=dict(url= f"data:image/{os.path.splitext(x)[1]};base64,"+encoded_image.decode('utf-8'))))
    # print(messages)
    logger.error(f'type:{type}')
    logger.error(f'messages:{messages[0]}')

    completion = client.chat.completions.create(
        # model="hunyuan-vision",
        model="moonshot-v1-128k-vision-preview",
        messages=messages,
        temperature=0.6,
        response_format={"type": "json_object"},
    )
    # if( not isinstance(eval(completion.choices[0].message.content),dict)):
    #     a=1/0
    print(completion.choices[0].message.content)
    return completion.choices[0].message.content

# print(completion.choices[0].message.content)