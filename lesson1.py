from haystack import Document

# Create our first document
doc = Document(
    content="SAP EWM manages warehouse operations."
)

# Display the document
print(doc.content)