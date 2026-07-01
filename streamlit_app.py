import streamlit as st
from io import BytesIO
from pdfmerger import merge_pdfs


st.set_page_config(page_title="PDF Merger", layout="centered")
st.title("PDF Merger")

uploaded = st.file_uploader("Upload PDF files in the desired order", type=["pdf"], accept_multiple_files=True)

if uploaded:
    st.subheader("Files")
    for f in uploaded:
        st.write(f.name)

    out_name = st.text_input("Output filename", value="merged_output.pdf")

    if st.button("Merge PDFs"):
        # Prepare file-like objects for merger
        file_objs = []
        for f in uploaded:
            f.seek(0)
            file_objs.append(BytesIO(f.read()))

        out_buf = BytesIO()
        merge_pdfs(file_objs, out_buf)
        out_buf.seek(0)

        st.success("Merged PDF ready")
        st.download_button("Download merged PDF", data=out_buf, file_name=out_name, mime="application/pdf")

else:
    st.info("Upload two or more PDF files to get started.")
