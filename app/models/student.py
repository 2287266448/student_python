from datetime import datetime
from typing import Dict, Any

# In-memory database for demonstration
# In production, use a real database like PostgreSQL, MySQL, or MongoDB
students_db: Dict[int, Dict[str, Any]] = {
    1: {
        "id": 1,
        "name": "张三",
        "email": "zhangsan@example.com",
        "age": 20,
        "major": "Computer Science",
        "gpa": 3.8,
        "created_at": datetime(2023, 1, 1),
        "updated_at": datetime(2023, 1, 1)
    },
    2: {
        "id": 2,
        "name": "李四",
        "email": "lisi@example.com",
        "age": 21,
        "major": "Mathematics",
        "gpa": 3.6,
        "created_at": datetime(2023, 1, 2),
        "updated_at": datetime(2023, 1, 2)
    },
    3: {
        "id": 3,
        "name": "王五",
        "email": "wangwu@example.com",
        "age": 19,
        "major": "Physics",
        "gpa": 3.9,
        "created_at": datetime(2023, 1, 3),
        "updated_at": datetime(2023, 1, 3)
    }
}