import os
import cv2
import numpy as np
from Detect_face import detectFace

class LBPH_SVM_model:
    def __init__(self):
        self.model = cv2.face.LBPHFaceRecognizer_create()
        self.names = []
        self.images = []
        self.labels = []
        
    def makeCroppedImage(self):
        dataset_folder = "dataset/"
        tmp_names = [] # danh sách tạm thời để lưu trữ tên
        tmp_images = [] # danh sách tạm thời để lưu trữ hình ảnh

        for folder in os.listdir(dataset_folder):
            for name in os.listdir(os.path.join(dataset_folder, folder))[:70]: # limit only 70 face per class
                if name.find(".jpg") > -1 :
                    img = cv2.imread(os.path.join(dataset_folder + folder, name))
                    tmp_images.append(img)
                    tmp_names.append(folder)
            
        self.labels = np.unique(tmp_names)

        croped_images = []
        for i, img in enumerate(tmp_images) :
            img = detectFace(img, i)
            if img is not None :
                croped_images.append(img)
                self.names.append(tmp_names[i])
                
        return croped_images
    
    def makeNameVec(self ):
        croped_images = self.makeCroppedImage()
        name_vec = np.array([np.where(name == self.labels)[0][0] for name in self.names])
        return croped_images, name_vec
    
    def train(self):
        croped_images1 = self.makeCroppedImage()
        name_vec = self.makeNameVec()[1]
        
        self.model.train(croped_images1, name_vec)
        self.model.save("lbph_model.yml")
        
    
model = LBPH_SVM_model()

print(len(model.makeNameVec()[0]),len(model.makeNameVec()[1]) )

        
        

