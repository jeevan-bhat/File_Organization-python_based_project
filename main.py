import os
import shutil

docs=list()

all_documents=os.listdir()
for document in all_documents:
    # print(document)       # for checking purpose
    if document.endswith((".pdf",".jpeg",".png",".pdf")):#can add other docs types if  exists
        docs.append(document)
def orderarranging():
    for doc in docs:
        # print(doc) # this is only for checking purpose


        if doc.endswith(".pdf"):
            folder_path="pdf's"
            if os.path.exists(folder_path):
                shutil.move(f"{doc}",f"{folder_path}/{doc}")
            else:
                os.mkdir("pdf's")
                shutil.move(f"{doc}",f"{folder_path}/{doc}")

        elif doc.endswith(".png"):
            folder_path="png's"
            if os.path.exists(folder_path):
                shutil.move(f"{doc}",f"{folder_path}/{doc}")
            else:
                os.mkdir("png's")
                shutil.move(f"{doc}",f"{folder_path}/{doc}")

        else:
            folder_path="jpeg's"
            if os.path.exists(folder_path):
                shutil.move(f"{doc}",f"{folder_path}/{doc}")
            else:
                os.mkdir("jpeg's")
                shutil.move(f"{doc}",f"{folder_path}/{doc}")


#if there exists different types of documents then add it here


# print(docs)  #this is only for checking purpose


# os.mkdir("name")    #this is only for checking purpose


orderarranging()