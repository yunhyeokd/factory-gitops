# Python 3.13이 들어 있는 이미지에서 시작 (slim: 용량이 작은 버전)
FROM public.ecr.aws/docker/library/python:3.13-slim

# 이미지 안에서 작업할 폴더를 /app으로 지정
WORKDIR /app

# 지금 폴더의 모든 파일을 이미지의 /app 폴더로 복사
COPY . .

# 컨테이너가 시작되면 line.py 실행
# (line은 데이터를 보내기만 하므로 EXPOSE가 없음)
CMD ["python", "line.py"]