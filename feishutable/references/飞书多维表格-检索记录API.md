# 飞书多维表格 - 检索记录 API

## 概述

本文档描述了飞书多维表格（Bitable）的检索记录接口，用于在指定数据表中搜索符合条件的记录。

**接口文档地址**: https://open.feishu.cn/document/docs/bitable-v1/app-table-record/search

---

## 基本信息

| 项目 | 内容 |
|------|------|
| **接口路径** | `POST /open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/search` |
| **请求方式** | POST |
| **请求地址** | `https://open.feishu.cn/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/search` |
| **调用频率** | 20 QPS |

---

## 请求头

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| Authorization | string | 是 | 授权凭证，格式：`Bearer {user_access_token}` 或 `Bearer {tenant_access_token}` |

---

## 路径参数

| 参数 | 类型 | 必填 | 说明 | 示例值 |
|------|------|------|------|--------|
| app_token | string | 是 | 多维表格的唯一标识 | `bascnKMKGS5oD3lmCHq9euO8cGh` |
| table_id | string | 是 | 数据表的唯一标识 | `tblTONn0A0CbGRDX` |

---

## 查询参数

| 参数 | 类型 | 必填 | 说明 | 可选值 | 默认值 |
|------|------|------|------|--------|--------|
| user_id_type | string | 否 | 用户ID类型 | `open_id`, `union_id`, `user_id` | `open_id` |
| page_token | string | 否 | 分页标记，用于获取下一页数据 | - | - |
| page_size | int | 否 | 每页返回的记录数，最大500 | 1-500 | 20 |

---

## 请求体

| 参数 | 类型 | 必填 | 说明 | 示例值 |
|------|------|------|------|--------|
| view_id | string | 否 | 视图唯一标识符 | `vewp7nmiS4` |
| field_names | string[] | 否 | 需要返回的字段名称数组 | `["字段1", "字段2"]` |
| sort | object[] | 否 | 排序条件，参考排序参数填写指南 | - |
| filter | object | 否 | 过滤条件，参考记录过滤参数填写指南 | - |
| automatic_fields | boolean | 否 | 是否自动返回创建时间、修改时间、创建人、修改人 | `false` |

### filter 参数结构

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

#### filter.conjunction

| 值 | 说明 |
|------|------|
| `and` | 逻辑与（默认） |
| `or` | 逻辑或 |

#### filter.conditions[].operator

| 运算符 | 说明 | 适用字段类型 |
|--------|------|-------------|
| `is` | 等于 | 所有类型 |
| `isNot` | 不等于 | 所有类型 |
| `contains` | 包含 | 文本、单选、多选 |
| `doesNotContain` | 不包含 | 文本、单选、多选 |
| `isEmpty` | 为空 | 所有类型 |
| `isNotEmpty` | 不为空 | 所有类型 |
| `isGreater` | 大于 | 数字、日期 |
| `isGreaterEqual` | 大于等于 | 数字、日期 |
| `isLess` | 小于 | 数字、日期 |
| `isLessEqual` | 小于等于 | 数字、日期 |

#### filter.conditions[].value

- `value` 必须为数组格式
- 文本字段：直接使用字符串值，如 `["关键词"]`
- 数字字段：使用字符串格式的数字，如 `["100"]`
- 日期字段：使用日期字符串，如 `["2024-12-31"]`

---

## 请求示例

### 示例1：基础搜索

```json
{
  "field_names": ["姓名", "状态"],
  "page_size": 10
}
```

### 示例2：带过滤条件

```json
{
  "filter": {
    "conjunction": "and",
    "conditions": [
      {
        "field_name": "状态",
        "operator": "is",
        "value": ["已完成"]
      },
      {
        "field_name": "创建时间",
        "operator": "isGreaterEqual",
        "value": ["2024-01-01"]
      }
    ]
  },
  "page_size": 20
}
```

### 示例3：带排序条件

```json
{
  "field_names": ["姓名", "金额"],
  "sort": [
    {
      "field_name": "金额",
      "desc": true
    }
  ],
  "page_size": 50
}
```

### 示例4：自动字段

```json
{
  "automatic_fields": true,
  "field_names": ["姓名"]
}
```

当 `automatic_fields` 为 `true` 时，返回的记录会包含：
- `created_by` - 创建人信息
- `created_time` - 创建时间（时间戳）
- `last_modified_by` - 最后修改人信息
- `last_modified_time` - 最后修改时间（时间戳）

---

## 响应参数

### 成功响应

| 参数 | 类型 | 说明 |
|------|------|------|
| code | int | 错误码，0表示成功 |
| msg | string | 错误描述信息 |
| data | object | 响应数据 |
| data.has_more | boolean | 是否还有更多数据 |
| data.page_token | string | 下一页的分页标记 |
| data.items | object[] | 记录列表 |

### items 数组中的记录对象

| 参数 | 类型 | 说明 |
|------|------|------|
| record_id | string | 记录唯一标识 |
| created_by | object | 创建人信息（当 automatic_fields=true 时返回） |
| created_by.id | string | 创建人ID |
| created_by.name | string | 创建人名称 |
| created_by.en_name | string | 创建人英文名 |
| created_by.avatar_url | string | 创建人头像URL |
| created_by.email | string | 创建人邮箱 |
| created_time | long | 创建时间（时间戳，当 automatic_fields=true 时返回） |
| fields | object | 字段值对象 |

---

## 响应示例

### 成功响应

```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "has_more": false,
    "page_token": "",
    "items": [
      {
        "record_id": "rec123456789",
        "created_by": {
          "id": "ou_92945f86a98bba075174776959c90eda",
          "name": "张三",
          "en_name": "ZhangSan",
          "avatar_url": "https://xxx.com/avatar.jpg",
          "email": "zhangsan@example.com"
        },
        "created_time": 1691049973000,
        "fields": {
          "姓名": "张三",
          "状态": "已完成",
          "金额": 1000
        }
      }
    ]
  }
}
```

### 错误响应

```json
{
  "code": 1254040,
  "msg": "BaseTokenNotFound",
  "data": {}
}
```

---

## 错误码

### 通用错误码

| HTTP状态码 | 错误码 | 描述 | 排查建议 |
|-----------|--------|------|---------|
| 200 | 1254000 | WrongRequestJson | 请求格式错误 |
| 200 | 1254001 | WrongRequestBody | 请求体错误 |
| 200 | 1254002 | Fail | 内部错误 |
| 200 | 1254003 | WrongBaseToken | app_token错误 |
| 200 | 1254004 | WrongTableId | table_id错误 |
| 200 | 1254007 | EmptyValue | 值为空 |
| 200 | 1254008 | EmptyView | 视图为空 |
| 200 | 1254009 | WrongFieldId | 字段ID错误 |
| 200 | 1254010 | ReqConvError | 请求转换错误 |
| 200 | 1254013 | TableNameDuplicated | 表名重复 |
| 200 | 1254040 | BaseTokenNotFound | app_token不存在 |
| 200 | 1254041 | TableIdNotFound | 表不存在 |
| 200 | 1254044 | FieldIdNotFound | 字段不存在 |
| 200 | 1254066 | UserFieldConvFail | 人员字段值格式错误 |
| 200 | 1254290 | TooManyRequest | 请求过于频繁，请稍后重试 |
| 200 | 1254291 | Write conflict | 写操作冲突，不支持并发调用 |
| 403 | 1254302 | Permission denied | 无访问权限，请检查高级权限设置 |
| 200 | 1255001 | InternalError | 内部错误 |

### 人员字段错误码详情

错误码 1254066 可能的原因：
- `user_id_type` 参数指定的ID类型与提供的ID类型不匹配
- 跨应用使用了 `open_id`（建议跨应用使用 `user_id`）
- 不同应用的 `open_id` 不能混用

---

## 使用示例

### Python 示例

```python
import requests

def search_records(app_token, table_id, access_token):
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/search"
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    data = {
        "filter": {
            "conjunction": "and",
            "conditions": [
                {
                    "field_name": "状态",
                    "operator": "is",
                    "value": ["已完成"]
                }
            ]
        },
        "page_size": 50,
        "automatic_fields": True
    }
    
    response = requests.post(url, headers=headers, json=data)
    return response.json()

# 使用
result = search_records("your_app_token", "your_table_id", "your_access_token")
print(result)
```

### Node.js 示例

```javascript
const axios = require('axios');

async function searchRecords(appToken, tableId, accessToken) {
  const url = `https://open.feishu.cn/open-apis/bitable/v1/apps/${appToken}/tables/${tableId}/records/search`;
  
  const response = await axios.post(url, {
    filter: {
      conjunction: 'and',
      conditions: [
        {
          field_name: '状态',
          operator: 'is',
          value: ['已完成']
        }
      ]
    },
    page_size: 50,
    automatic_fields: true
  }, {
    headers: {
      Authorization: `Bearer ${accessToken}`,
      'Content-Type': 'application/json'
    }
  });
  
  return response.data;
}

// 使用
const result = await searchRecords('your_app_token', 'your_table_id', 'your_access_token');
console.log(result);
```

---

## 相关文档

- [多维表格概述](https://open.feishu.cn/document/ukTMukTMukTM/ugzMzNTMzNyMDO)
- [记录过滤参数填写指南](https://open.feishu.cn/document/ukTMukTMukTM/uADOzUjLwgDM14CM4ATN)
- [排序参数填写指南](https://open.feishu.cn/document/ukTMukTMukTM/uACN04yNwAjLVCQN)
- [获取访问凭证](https://open.feishu.cn/document/ukTMukTMukTM/uMTNzUjLzEDM14CM3ATN)

---

## 更新日志

| 日期 | 版本 | 更新内容 |
|------|------|---------|
| 2025-02-24 | 1.0.0 | 初始版本 |
