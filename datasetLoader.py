import os
import numpy as np 
import cv2

class KITTILoader:
    "Loads KITTI w/ sequences, calibrations and ground truths"

    def __init__(self, dataset, sequence):
        self.sequenceDir = os.path.join(dataset, 'sequences', sequence)
        self.imgDir = os.path.join(self.sequenceDir, 'image_0')
        self.groundTruths = os.path.join(dataset, 'poses', sequence + '.txt')

        self.imgFiles = sorted(os.listdir(self.imgDir))
        self.camMatrix = self.calibrationLoader()
        self.gtPoses = self.poseLoader()

    def calibrationLoader(self):
        file = os.path.join(self.sequenceDir, 'calib.txt')

        with open(file, 'r') as f:
            line = f.readline()
        vals = np.array(line.strip().split()[1:], dtype = np.float64)
        
        "Creates proejction matrix and slices it to get intrinsic matrix"
        k = vals.reshape(3, 4)[:, :3] 
        "print(k[0,2])"
        return k

    def poseLoader(self):
        poses = []
        
        with open(self.groundTruths, 'r') as file:
            for line in file:
                pose = np.array(line.strip().split(), dtype = np.float64).reshape(3,4)
                poses.append(pose)
        return poses
    
    "Gets any frame from index"
    def getFrame(self, index):
        path = os.path.join(self.imgDir, self.imgFiles[index])
        return cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    
    "Gets the true ecludian distance between frames"
    def getGroundTruthDist(self, index):
        if index == 0:
            return 1

        currFrame = self.groundTruths[index][:, :3]
        prevFrame = self.groundTruths[index - 1][:, :3]
        
        return np.linalg.norm(currFrame - prevFrame)
    
    def getFrameCount(self):
        return len(self.imgFiles)

    
"test = KITTILoader('/home/pawlak/dataset', '00')"