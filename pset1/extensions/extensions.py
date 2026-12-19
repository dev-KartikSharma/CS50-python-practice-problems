name = input("File name: ").strip()

file_types = {
    "gif" : "image/gif",
    "jpg" : "image/jpg",
    "jpeg" : "image/jpeg",
    "png" : "image/png",
    "pdf" : "application/pdf",
    "txt" : "text/plain",
    "zip" : "application/zip",
    "bin" : "application/octet-stream"
}

ext = name.rsplit(".", 1)[-1] if "." in name else "" # str.split or str.rsplit(sep=None, maxsplit=-1)
print(ext)
print(file_types.get(ext, "application/octet-stream")) # dict.get(<key to find>, <default value if not found>)