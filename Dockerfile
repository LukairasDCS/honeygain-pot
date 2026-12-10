FROM python:3.12-slim
RUN pip install --no-cache-dir requests
COPY pot.py /app/pot.py
CMD ["python", "-u", "/app/pot.py"]
