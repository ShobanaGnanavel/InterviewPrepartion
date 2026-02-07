from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from PyPDF2 import PdfReader

app = FastAPI()

@app.post("/")
async def extract_pdf(file: UploadFile = File(...)):
    reader = PdfReader(file.file)
    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return JSONResponse(content={"pdf_data": text})

g = (i for i in range(3))

list(g)
list(g)
#  Output
# [0, 1, 2]
# []

a = [1, 2, 3]
b = a
c = a[:]

print(a is b)
print(a is c)
# True
# False
