FROM python:3.6-slim
WORKDIR /app
COPY . .
RUN pip install -e .
EXPOSE 5000
CMD ["python", "-m", "freightline.web"]
