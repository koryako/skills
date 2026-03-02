---
name: feishutable
description: 飞书多维表格（Bitable）操作技能，支持创建表格、管理字段（增删改查）、管理记录（增删改查、检索）等完整的多维表格操作能力。触发条件：当用户提到飞书多维表格、bitable、表格操作、字段管理、记录管理、增删改查等功能时使用此skill。
---

# 飞书多维表格操作 Skill

本skill提供飞书多维表格（Bitable）的完整操作能力，包括表格管理、字段管理、记录管理等。

## 快速开始

### 必要参数

所有API调用需要以下参数：
- `app_token`: 多维表格的唯一标识
- `table_id`: 数据表的唯一标识  
- `access_token`: 飞书开放平台访问凭证（Bearer token）

### 基础API端点

```
Base URL: https://open.feishu.cn/open-apis/bitable/v1
```

## 功能模块

### 1. 表格管理

| 操作 | 方法 | 端点 |
|------|------|------|
| 获取表格列表 | GET | `/apps/:app_token/tables` |
| 创建表格 | POST | `/apps/:app_token/tables` |
| 删除表格 | DELETE | `/apps/:app_token/tables/:table_id` |

### 2. 字段管理

详细API参考 [bitable-field-api.md](references/bitable-field-api.md)

| 操作 | 方法 | 端点 |
|------|------|------|
| 获取字段列表 | GET | `/apps/:app_token/tables/:table_id/fields` |
| 创建字段 | POST | `/apps/:app_token/tables/:table_id/fields` |
| 更新字段 | PUT | `/apps/:app_token/tables/:table_id/fields/:field_id` |
| 删除字段 | DELETE | `/apps/:app_token/tables/:table_id/fields/:field_id` |

**字段类型参考：**

| type值 | ui_type | 说明 |
|--------|---------|------|
| 1 | Text | 多行文本 |
| 2 | Number | 数字 |
| 3 | SingleSelect | 单选 |
| 4 | MultiSelect | 多选 |
| 5 | DateTime | 日期时间 |
| 7 | Checkbox | 复选框 |
| 11 | User | 人员 |
| 13 | Phone | 电话号码 |
| 15 | Url | 超链接 |
| 17 | Attachment | 附件 |
| 20 | Formula | 公式 |
| 1001 | CreatedTime | 创建时间 |
| 1002 | ModifiedTime | 修改时间 |
| 1003 | CreatedUser | 创建人 |
| 1004 | ModifiedUser | 修改人 |

### 3. 记录管理

| 操作 | 方法 | 端点 |
|------|------|------|
| 获取记录列表 | GET | `/apps/:app_token/tables/:table_id/records` |
| 创建记录 | POST | `/apps/:app_token/tables/:table_id/records` |
| 更新记录 | PUT | `/apps/:app_token/tables/:table_id/records/:record_id` |
| 删除记录 | DELETE | `/apps/:app_token/tables/:table_id/records/:record_id` |
| **检索记录** | POST | `/apps/:app_token/tables/:table_id/records/search` |

### 4. 记录检索（高级查询）

详细API参考 [飞书多维表格-检索记录API.md](references/飞书多维表格-检索记录API.md)

**检索端点：** `POST /apps/:app_token/tables/:table_id/records/search`

**请求体参数：**
- `view_id`: 视图唯一标识符（可选）
- `field_names`: 返回的字段名称数组
- `sort`: 排序条件数组
- `filter`: 过滤条件对象
- `automatic_fields`: 是否返回创建人/修改人等自动字段
- `page_size`: 每页记录数（最大500）

**filter过滤条件结构：**
```json
{
  "filter": {
    "conjunction": "and",
    "conditions": [
      {
        "field_name": "字段名称",
        "operator": "is",
        "value": ["值"]
      }
    ]
  }
}
```

## 使用示例

### 第一步：获取表格字段信息

操作多维表格前，建议先获取字段列表，了解字段名称和类型：

```python
import requests

def list_fields(app_token, table_id, access_token):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/fields"
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(url, headers=headers)
    data = response.json()
    
    # 提取字段信息
    fields = []
    for item in data['data']['items']:
        fields.append({
            'name': item['field_name'],
            'id': item['field_id'],
            'type': item['ui_type']
        })
        print(f"字段: {item['field_name']} (ID: {item['field_id']}, 类型: {item['ui_type']})")
    return fields
```

**返回字段结构示例：**
```json
[
  {"name": "订单编号", "id": "fldItJh43c", "type": "Text"},
  {"name": "产品名称", "id": "fldjxWeUtj", "type": "Text"},
  {"name": "采购单价", "id": "fld3aN3LUz", "type": "Number"},
  {"name": "采购数量", "id": "fldxtnmGs2", "type": "Number"},
  {"name": "总金额", "id": "fldR9W0Z9M", "type": "Formula"},
  {"name": "采购时间", "id": "fldgPfdRUA", "type": "DateTime"},
  {"name": "送货地址", "id": "fldjFCWvBb", "type": "Text"},
  {"name": "注释", "id": "fldCo8aEkc", "type": "Text"}
]
```

### 第二步：创建记录

```python
import requests
import time

def create_record(app_token, table_id, access_token, fields_data):
    """
    创建记录
    fields_data: dict, 字段名和值的映射
    """
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    # 处理日期字段 - 必须转换为Unix时间戳
    for key, value in fields_data.items():
        if isinstance(value, str) and '/' in value and len(value) == 10:
            # 尝试解析日期格式如 "2026/02/24"
            try:
                timestamp = int(time.mktime(time.strptime(value, '%Y/%m/%d')))
                fields_data[key] = timestamp
            except:
                pass
    
    data = {"fields": fields_data}
    response = requests.post(url, headers=headers, json=data)
    result = response.json()
    
    if result.get('code') == 0:
        print(f"创建成功! record_id: {result['data']['record']['record_id']}")
    else:
        print(f"创建失败: {result}")
    
    return result

# 使用示例
fields_data = {
    "订单编号": "PO001",
    "产品名称": "测试产品",
    "采购单价": 100,
    "采购数量": 5,
    "采购时间": "2026/02/24",  # 字符串格式，函数内会自动转换
    "送货地址": "测试地址"
}
result = create_record("app_token", "table_id", "access_token", fields_data)
```

### 第三步：查询记录

```python
def list_records(app_token, table_id, access_token, page_size=20):
    """获取记录列表"""
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records"
    headers = {"Authorization": f"Bearer {access_token}"}
    
    params = {"page_size": page_size}
    response = requests.get(url, headers=headers, params=params)
    return response.json()

def search_records(app_token, table_id, access_token, filter_config=None):
    """
    检索记录（支持过滤条件）
    filter_config: 过滤条件配置
    """
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/search"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    data = {
        "page_size": 50,
        "automatic_fields": True
    }
    
    if filter_config:
        data["filter"] = filter_config
    
    response = requests.post(url, headers=headers, json=data)
    return response.json()

# 示例：按条件检索
filter_config = {
    "conjunction": "and",
    "conditions": [
        {
            "field_name": "订单编号",
            "operator": "is",
            "value": ["PO001"]
        }
    ]
}
result = search_records("app_token", "table_id", "access_token", filter_config)
```

### Node.js 示例

```javascript
const axios = require('axios');

const BASE_URL = 'https://open.feishu.cn/open-apis/bitable/v1';

const getHeaders = (accessToken) => ({
  Authorization: `Bearer ${accessToken}`,
  'Content-Type': 'application/json'
});

// 获取字段列表
async function listFields(appToken, tableId, accessToken) {
  const url = `${BASE_URL}/apps/${appToken}/tables/${tableId}/fields`;
  const response = await axios.get(url, { headers: getHeaders(accessToken) });
  return response.data.data.items.map(item => ({
    name: item.field_name,
    id: item.field_id,
    type: item.ui_type
  }));
}

// 创建记录（日期字段需要Unix时间戳）
async function createRecord(appToken, tableId, accessToken, fields) {
  const url = `${BASE_URL}/apps/${appToken}/tables/${tableId}/records`;
  
  // 处理日期字段
  const processedFields = { ...fields };
  for (const [key, value] of Object.entries(fields)) {
    if (typeof value === 'string' && /\d{4}\/\d{2}\/\d{2}/.test(value)) {
      processedFields[key] = Math.floor(new Date(value).getTime() / 1000);
    }
  }
  
  const response = await axios.post(url, { fields: processedFields }, { 
    headers: getHeaders(accessToken) 
  });
  return response.data;
}

// 检索记录
async function searchRecords(appToken, tableId, accessToken, filter) {
  const url = `${BASE_URL}/apps/${appToken}/tables/${tableId}/records/search`;
  const response = await axios.post(url, {
    filter,
    page_size: 50,
    automatic_fields: true
  }, { headers: getHeaders(accessToken) });
  return response.data;
}
```

## 常见错误码

| HTTP Status | Error Code | 说明 | 解决方案 |
|-------------|------------|------|----------|
| 400 | 1254001 | WrongRequestBody | 请求体格式错误 |
| 400 | 1254003 | WrongBaseToken | AppToken错误 |
| 400 | 1254004 | WrongTableId | Table ID错误 |
| 404 | 1254040 | BaseTokenNotFound | AppToken不存在 |
| 404 | 1254041 | TableIdNotFound | 表格不存在 |
| 200 | 1254045 | FieldNameNotFound | 字段名不存在，检查字段名称是否正确 |
| 200 | 1254064 | DatetimeFieldConvFail | 日期字段转换失败，日期需使用Unix时间戳 |
| 200 | 1254018 | InvalidFilter | 过滤条件无效 |
| 403 | 1254302 | Permission denied | 无访问权限，需在高级权限设置中添加应用 |
| 429 | 1254290 | TooManyRequest | 请求过快，请稍后重试 |

## 重要注意事项

### 1. 日期字段处理 ⚠️
- **日期字段必须使用Unix时间戳**（秒），不能使用字符串格式如"2026/02/24"
- 可以使用以下方式转换：
```python
import time
# 字符串转时间戳
timestamp = int(time.mktime(time.strptime('2026/02/24', '%Y/%m/%d')))
# 或
timestamp = int(new Date('2026/02/24').getTime() / 1000)
```

### 2. 字段名称编码
- 建议使用Python/Node.js发送请求，避免curl命令的中文编码问题
- 确保请求头设置 `"Content-Type": "application/json"`

### 3. 获取字段信息
- 操作表格前先调用 `/fields` 接口获取字段列表
- 了解字段的 `field_id` 和 `field_name`
- 公式字段（Formula）不需要手动填写，由系统自动计算

### 4. 权限设置
- 确保应用在多维表格的**高级权限设置**中有访问权限
- 可以在飞书多维表格右上角 → 高级权限中添加应用

### 5. 频率限制
- API调用频率限制为20 QPS
- 大量操作时注意添加延时

### 6. 分页处理
- 记录列表接口返回 `has_more` 和 `page_token` 用于分页
- 检索接口也支持分页，page_size最大500
