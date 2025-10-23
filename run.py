#!/usr/bin/env python3
"""
FastAPI Application Runner
Run this script to start the FastAPI development server
"""

import uvicorn
from app.core.config import settings

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=12000,
        reload=settings.debug,
        access_log=True,
        log_level="info"
    )