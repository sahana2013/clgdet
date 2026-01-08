FROM python:3.11-slim

WORKDIR /collegedetails

RUN python -m pip install --upgrade pip
RUN python -m pip install pytest

COPY collegedetails.py .
COPY test_case.py .

ENTRYPOINT ["sh", "-c", "echo '===== Docker Test =====' && pytest -v && python collegedetails.py \"$@\"", "--"]