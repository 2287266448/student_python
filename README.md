# Student Management API

一个基于 FastAPI 的学生管理系统 API，提供学生信息的增删改查功能和用户认证。

## 功能特性

- 🚀 基于 FastAPI 构建，性能优异
- 📝 完整的学生信息 CRUD 操作
- 🔐 JWT 用户认证和授权
- 📊 自动生成 API 文档 (Swagger UI)
- 🔍 学生信息搜索功能
- ✅ 数据验证和错误处理
- 🌐 CORS 支持

## 项目结构

```
student_python/
├── app/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py          # 应用配置
│   │   └── security.py        # 安全相关功能
│   ├── models/
│   │   ├── __init__.py
│   │   └── student.py         # 数据模型
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py            # 认证路由
│   │   └── students.py        # 学生管理路由
│   └── schemas/
│       ├── __init__.py
│       ├── auth.py            # 认证相关模式
│       └── student.py         # 学生数据模式
├── main.py                    # FastAPI 应用入口
├── run.py                     # 应用启动脚本
├── requirements.txt           # Python 依赖
├── pyproject.toml            # 项目配置
├── .env.example              # 环境变量示例
└── README.md                 # 项目文档
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并根据需要修改配置：

```bash
cp .env.example .env
```

### 3. 启动应用

使用 Python 直接运行：
```bash
python main.py
```

或使用启动脚本：
```bash
python run.py
```

或使用 uvicorn：
```bash
uvicorn main:app --host 0.0.0.0 --port 12000 --reload
```

### 4. 访问应用

- API 文档 (Swagger UI): http://localhost:12000/docs
- ReDoc 文档: http://localhost:12000/redoc
- API 根路径: http://localhost:12000/

## API 端点

### 认证相关

- `POST /api/v1/login` - 用户登录
- `GET /api/v1/me` - 获取当前用户信息
- `POST /api/v1/logout` - 用户登出

### 学生管理

- `GET /api/v1/students` - 获取学生列表
- `POST /api/v1/students` - 创建新学生
- `GET /api/v1/students/{student_id}` - 获取特定学生信息
- `PUT /api/v1/students/{student_id}` - 更新学生信息
- `DELETE /api/v1/students/{student_id}` - 删除学生
- `GET /api/v1/students/search/` - 搜索学生

### 系统相关

- `GET /` - 根路径，返回 API 信息
- `GET /health` - 健康检查

## 默认用户账号

系统预设了两个测试账号：

1. **管理员账号**
   - 用户名: `admin`
   - 密码: `admin123`
   - 角色: `admin`

2. **普通用户账号**
   - 用户名: `user`
   - 密码: `user123`
   - 角色: `user`

## 示例数据

系统预置了三个学生数据：

1. 张三 - zhangsan@example.com - 计算机科学专业
2. 李四 - lisi@example.com - 数学专业
3. 王五 - wangwu@example.com - 物理专业

## API 使用示例

### 1. 用户登录

```bash
curl -X POST "http://localhost:12000/api/v1/login" \
     -H "Content-Type: application/json" \
     -d '{"username": "admin", "password": "admin123"}'
```

### 2. 获取学生列表

```bash
curl -X GET "http://localhost:12000/api/v1/students"
```

### 3. 创建新学生

```bash
curl -X POST "http://localhost:12000/api/v1/students" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "赵六",
       "email": "zhaoliu@example.com",
       "age": 22,
       "major": "Engineering",
       "gpa": 3.7
     }'
```

### 4. 搜索学生

```bash
curl -X GET "http://localhost:12000/api/v1/students/search/?name=张&major=Computer"
```

## 开发说明

### 数据存储

当前版本使用内存数据库进行演示。在生产环境中，建议使用以下数据库：

- PostgreSQL
- MySQL
- MongoDB
- SQLite

### 安全注意事项

1. 修改 `SECRET_KEY` 为强密码
2. 在生产环境中使用 HTTPS
3. 配置适当的 CORS 策略
4. 使用哈希密码存储
5. 实现适当的权限控制

### 扩展功能

可以考虑添加以下功能：

- 数据库集成 (SQLAlchemy)
- 用户注册功能
- 角色权限管理
- 文件上传 (头像等)
- 邮件通知
- 日志记录
- 单元测试
- Docker 容器化

## 技术栈

- **FastAPI** - 现代、快速的 Web 框架
- **Pydantic** - 数据验证和设置管理
- **Uvicorn** - ASGI 服务器
- **Python-Jose** - JWT 令牌处理
- **Passlib** - 密码哈希
- **Python-multipart** - 表单数据处理

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！