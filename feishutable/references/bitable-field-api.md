# 飞书多维表格字段管理 API

> 来源: https://open.feishu.cn/document/server-docs/docs/bitable-v1/app-table-field/list

---

## 字段管理 API 概览

| 方法 | 端点 | 说明 |
|------|------|------|
| GET | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields` | 获取表格字段列表 |
| POST | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields` | 创建字段 |
| PUT | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields/:field_id` | 更新字段 |
| DELETE | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields/:field_id` | 删除字段 |

---

## 1. 获取字段列表 (GET)

### 基本信息

- **端点**: `GET /open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields`
- **说明**: 获取指定表格的所有字段列表

### 请求参数

#### Path Parameters

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| app_token | string | 是 | Base 应用唯一标识 |
| table_id | string | 是 | 表格唯一标识 |

### 响应示例

```json
{
  "data": {
    "fields": [
      {
        "field_id": "fld_abc123",
        "name": "Name",
        "type": "Text"
      },
      {
        "field_id": "fld_def456",
        "name": "Age",
        "type": "Number"
      }
    ]
  }
}
```

---

## 2. 创建字段 (POST)

### 基本信息

- **端点**: `POST /open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields`
- **说明**: 在表格中创建新字段

### 请求参数

#### Path Parameters

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| app_token | string | 是 | Base 应用唯一标识 |
| table_id | string | 是 | 表格唯一标识 |

#### Request Body

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| name | string | 是 | 字段名称 |
| type | string | 是 | 字段类型 (Text, Number, SingleSelect 等) |

### 响应示例

```json
{
  "data": {
    "field_id": "fld_new001"
  }
}
```

---

## 3. 更新字段 (PUT)

### 基本信息

- **端点**: `PUT /open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields/:field_id`
- **说明**: 更新表格中现有字段

### 请求参数

#### Path Parameters

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| app_token | string | 是 | Base 应用唯一标识 |
| table_id | string | 是 | 表格唯一标识 |
| field_id | string | 是 | 要更新的字段唯一标识 |

#### Request Body

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| name | string | 否 | 字段新名称 |
| type | string | 否 | 字段新类型 |

### 响应示例

```json
{
  "msg": "update field success"
}
```

---

## 4. 删除字段 (DELETE)

### 基本信息

- **端点**: `DELETE /open-apis/bitable/v1/apps/:app_token/tables/:table_id/fields/:field_id`
- **说明**: 删除表格中的指定字段

### 请求参数

#### Path Parameters

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| app_token | string | 是 | Base 应用唯一标识 |
| table_id | string | 是 | 表格唯一标识 |
| field_id | string | 是 | 要删除的字段唯一标识 |

### 响应示例

```json
{
  "msg": "delete field success"
}
```

---

## 附录：字段类型参考

| type 值 | ui_type | 说明 |
|---------|---------|------|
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
| 1001 | CreatedTime | 创建时间 |
| 1002 | ModifiedTime | 修改时间 |
| 1003 | CreatedUser | 创建人 |
| 1004 | ModifiedUser | 修改人 |

---

## 相关 API

### 表格管理 API

| 方法 | 端点 | 说明 |
|------|------|------|
| GET | `/open-apis/bitable/v1/apps/:app_token/tables` | 获取表格列表 |
| POST | `/open-apis/bitable/v1/apps/:app_token/tables` | 创建表格 |
| POST | `/open-apis/bitable/v1/apps/:app_token/tables/batch_create` | 批量创建表格 |
| DELETE | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id` | 删除表格 |
| POST | `/open-apis/bitable/v1/apps/:app_token/tables/batch_delete` | 批量删除表格 |

### 记录管理 API

| 方法 | 端点 | 说明 |
|------|------|------|
| GET | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records` | 获取记录列表 |
| POST | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records` | 创建记录 |
| PUT | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/:record_id` | 更新记录 |
| DELETE | `/open-apis/bitable/v1/apps/:app_token/tables/:table_id/records/:record_id` | 删除记录 |

---

## 常见错误码

| HTTP Status | Error Code | 说明 | 解决方案 |
|------------|------------|------|----------|
| 400 | 1254001 | WrongRequestBody | 请求体错误 |
| 400 | 1254003 | WrongBaseToken | AppToken 错误 |
| 400 | 1254004 | WrongTableId | Table ID 错误 |
| 400 | 1254013 | TableNameDuplicated | 表名重复 |
| 404 | 1254040 | BaseTokenNotFound | AppToken 未找到 |
| 404 | 1254041 | TableIdNotFound | 表格未找到 |
| 403 | 1254302 | Permission denied | 无访问权限，需要在高级权限设置中添加应用所在群组 |
| 429 | 1254290 | TooManyRequest | 请求过快，请稍后重试 |

---

*文档生成时间: 2026-02-24*
