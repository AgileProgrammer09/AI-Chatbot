# import io
# import pandas as pd
# from PyPDF2 import PdfReader
# import streamlit as st

# def upload_and_process_file():
#     uploaded_file = st.file_uploader(
#         "Upload a file",
#         type=["txt", "pdf", "csv", "docx", "jpg", "png"],
#         accept_multiple_files=False
#     )

#     if uploaded_file is not None:
#         file_bytes = uploaded_file.read()

#         if uploaded_file.type == "text/plain":
#             file_content = file_bytes.decode("utf-8")

#         elif uploaded_file.type == "application/pdf":
#             pdf_reader = PdfReader(io.BytesIO(file_bytes))
#             file_content = "\n".join([page.extract_text() for page in pdf_reader.pages])

#         elif uploaded_file.type == "text/csv":
#             df = pd.read_csv(io.BytesIO(file_bytes))
#             file_content = df.to_string()

#         elif uploaded_file.type.startswith("image/"):
#             file_content = f"User uploaded an image file: {uploaded_file.name}"

#         else:
#             file_content = f"Uploaded file type {uploaded_file.type} is not supported yet."

#         st.success("File uploaded successfully!")
#         st.text_area("File Content Preview", file_content[:2000])

#         return file_content

#     return None
