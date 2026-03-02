---
name: amazon-product-collector
description: |
  亚马逊美国商品数据采集工具。通过关键词搜索商品、通过ASIN获取商品详情、获取任务产品列表，
  支持顺序执行三个采集步骤，最终自动保存为JSON格式数据。
  
  触发场景：
  (1) 用户要求采集亚马逊商品数据
  (2) 用户要求获取亚马逊产品信息
  (3) 用户要求通过关键词搜索亚马逊商品
  (4) 用户要求通过ASIN查询亚马逊商品
  (5) 用户要求导出亚马逊商品数据
---

# 亚马逊商品数据采集

## 概述

本skill提供亚马逊美国站商品数据采集能力，支持三种采集方式按顺序执行，最终将数据保存为JSON文件。

## 前置条件

1. 已安装 oneliai的sdk：`pip install oneliai`
2. 已配置 OAuth 凭证（client_id、client_secret）
3. 了解目标商品的关键词或ASIN列表

## 采集流程

### Step 1: 通过关键词搜索商品

```python
from oneliai.client import AIClient

client = AIClient(
    client_id="your_client_id",
    client_secret="your_client_secret"
)

# 方式一：通过关键词搜索
result = await client.getAsinfromAmazon(
    title="无线蓝牙耳机",
    keywords="wireless earbuds"
)
# 返回: {"success": True, "missionid": "xxx"}
```

### Step 2: 通过ASIN获取商品信息

```python
# 方式二：通过ASIN获取商品详情
result = await client.getGoodinfofromAmazon(
    asins=["B09V3KXJPB", "B08N5WRWNW"],
    missionid=None  # 可选，使用上一步的missionid
)
```

### Step 3: 获取产品列表

```python
# 获取任务的ASIN列表
result = await client.productList(
    missionid="任务ID"
)
# 返回: {"data": [...]}
```

## 完整示例

```python
import asyncio
import json
import os

async def collect_amazon_products():
    """亚马逊商品数据采集完整流程"""
    
    # 1. 初始化客户端
    client = AIClient(
        client_id=os.getenv("ONELI_CLIENT_ID"),
        client_secret=os.getenv("ONELI_CLIENT_SECRET")
    )
    
    # 2. 关键词搜索商品
    keywords = "wireless bluetooth headphones"
    search_result = await client.getAsinfromAmazon(
        title="蓝牙耳机市场调研",
        keywords=keywords
    )
    missionid = search_result.get("missionid")
    print(f"关键词搜索完成，missionid: {missionid}")
    
    # 3. 等待数据采集完成，获取产品列表
    products = await client.productList(missionid=missionid)
    asins = [p.get("asin") for p in products.get("data", [])]
    print(f"获取到 {len(asins)} 个商品ASIN")
    
    # 4. 获取商品详情
    details = await client.getGoodinfofromAmazon(
        asins=asins[:10],  # 限制数量
        missionid=missionid
    )
    
    # 5. 获取所有分页数据
    all_data = await client.getallpageData(missionid=missionid)
    
    # 6. 保存为JSON
    output_file = f"amazon_products_{keywords.replace(' ', '_')}.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_data.get("data", []), f, ensure_ascii=False, indent=2)
    
    print(f"数据已保存到: {output_file}")
    return all_data

# 执行采集
result = asyncio.run(collect_amazon_products())
```

## 输出格式

### 关键词搜索结果

```json
{
  "success": true,
  "missionid": "app_xxx-xxx-xxx"
}
```

### 产品列表

```json
{
  "code": 200,
  "data": [
    {
      "asin": "B09V3KXJPB",
      "title": "Product Title",
      "price": "$99.99",
      "image": "https://...",
      "reviews": "4.5 out of 5 stars"
    }
  ]
}
```

### 完整商品数据

```json
[
  {
    "asin": "B09V3KXJPB",
    "product_title": "Wireless Earbuds",
    "price": 99.99,
    "rating": 4.5,
    "review_count": 1024,
    "bsr_sales": 5000,
    "image_url": "https://...",
    "shipping_info": "Free shipping",
    "main_category": "Electronics",
    "sub_category": "Headphones"
  }
]
```

## 保存为其他格式

### CSV格式

```python
import csv

def save_to_csv(data, filename="products.csv"):
    if not data:
        return
    
    # 获取所有字段
    fields = set()
    for item in data:
        fields.update(item.keys())
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(fields))
        writer.writeheader()
        writer.writerows(data)
    
    print(f"CSV保存完成: {filename}")

# 使用
save_to_csv(all_data.get("data", []), "products.csv")
```

### Excel格式

```python
import pandas as pd

def save_to_excel(data, filename="products.xlsx"):
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Excel保存完成: {filename}")

# 使用
save_to_excel(all_data.get("data", []), "products.xlsx")
```

## 错误处理

```python
try:
    result = await client.getAsinfromAmazon(
        title="产品调研",
        keywords="wireless earbuds"
    )
    
    if result.get("success"):
        missionid = result["missionid"]
        print(f"任务创建成功: {missionid}")
    else:
        print(f"任务创建失败: {result}")
        
except Exception as e:
    print(f"采集失败: {str(e)}")
```

## 性能优化

1. **批量处理**：每次ASIN查询建议控制在50个以内
2. **并发请求**：可使用 asyncio.gather 并发执行多个任务
3. **增量采集**：使用已有missionid继续采集新数据

## 常见问题

Q: 任务一直处于进行中？
A: 使用 check_mission_status 方法检查任务状态

Q: 如何查看采集进度？
A: 通过 findMissionbyid 查询任务详情

Q: 数据量太大怎么办？
A: 分批采集，每次使用不同的missionid
