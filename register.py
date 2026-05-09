import face_recognition.api as face_recognition
import cv2, os, time, pickle
import numpy as np
# from mtcnn import MTCNN
import json

def register_yourself(student_id):

    PATH = "static/data/"
    STORAGE_PATH = "storage/"

    try:
        os.makedirs(PATH)
    except:
        pass

    try:
        with open( os.path.join(STORAGE_PATH, "known_face_ids.pickle"),"rb") as fp:
            known_face_ids = pickle.load(fp)
        with open( os.path.join(STORAGE_PATH, "known_face_encodings.pickle"),"rb") as fp:
            known_face_encodings = pickle.load(fp)
    except:
        known_face_encodings = []
        known_face_ids = []

    try:
        with open( os.path.join(STORAGE_PATH, "id_idx.json"),"r") as fp:
            id_idx = json.load(fp)
    except:
        id_idx = {}

    try:
        video_capture = cv2.VideoCapture(0+ cv2.CAP_DSHOW)
    
        IMAGE_PATH = os.path.join(PATH, student_id)
    
        try:
            os.makedirs(IMAGE_PATH)
        except:
            pass
    
        try:
            start = id_idx[student_id]
        except :
            start = 0
    
        i = 0
        j = start
    
        check, image = video_capture.read()
    
        while j < start + 10: 
            i += 1
            check, image = video_capture.read()
            if(i % 30 == 0):
                cv2.imwrite(IMAGE_PATH + "/{}_".format(student_id) + str(j) + ".jpg", image)
                try:
                    known_face_encodings.append(face_recognition.face_encodings(image)[0])
                    known_face_ids.append(student_id)
                except:
                    continue
                j += 1    

                cv2.imshow('Capturing Images :',image)
                cv2.waitKey(2000)
                cv2.destroyWindow('Capturing Images :')
                
    
        with open( os.path.join(STORAGE_PATH, "known_face_ids.pickle"),"wb") as fp:
            pickle.dump(known_face_ids,fp)
        with open( os.path.join(STORAGE_PATH, "known_face_encodings.pickle"),"wb") as fp:
            pickle.dump(known_face_encodings,fp)
    
        id_idx[student_id] = start + 10
    
        video_capture.release()
        cv2.destroyAllWindows()
    
        with open( os.path.join(STORAGE_PATH, "id_idx.json"),"w") as outfile:
            json.dump(id_idx, outfile)

        return "Success"
    except Exception as e:
        print('error',e)
        return "Fail"
        
# register_yourself('yash')
