FROM python:3.12.3-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["fastmcp", "run", "./main_server.py:main_mcp_server", "--transport", "http", "--host", "0.0.0.0", "--port", "8000"]