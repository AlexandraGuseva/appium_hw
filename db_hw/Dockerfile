FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple pymysql pytest
COPY . .
CMD ["pytest", "test_db.py", "-v", "--host=prestashop-db"]