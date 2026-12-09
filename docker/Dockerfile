FROM python:3.12

WORKDIR /api

#installing dependencies
COPY docker/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY api/ .
COPY frontend/assets/ /frontend/assets/

#this doesn't expose the port itself
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]