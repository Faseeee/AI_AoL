import os
import random
import shutil

splitsize = .85
categories = []

source_folder = "I:\My Drive\Binus\Semester 3\Artificial Intelligence\datasetfood\imagenew"
folders = os.listdir(source_folder)
print(folders)

for subfolder in folders:
    if os.path.isdir(source_folder + "/" + subfolder):
        categories.append(subfolder)

categories.sort()
print(categories)

target_folder = "I:\My Drive\Binus\Semester 3\Artificial Intelligence\datasetfood\dataset_for_model"
existDataSetPath = os.path.exists(target_folder)
if existDataSetPath==False:
    os.mkdir(target_folder)

def split_data(SOURCE,TRAINING,VALIDATION,SPLIT_SIZE):
    files=[]

    for filename in os.listdir(SOURCE):
        file = SOURCE + filename
        print(file)
        if os.path.getsize(file) > 0:
            files.append(filename)
        else:
            print(filename + " is length , ignot it ....")
    print(len(files))

    trainingLength = int(len(files) * SPLIT_SIZE)
    shuffleSet = random.sample(files, len(files))
    trainingSet = shuffleSet[0:trainingLength]
    validSet = shuffleSet[trainingLength:]

    for filename in trainingSet:
        thisFile = SOURCE + filename
        destination = TRAINING + filename
        shutil.copyfile(thisFile, destination)

    for filename in validSet:
        thisFile = SOURCE + filename
        destination = VALIDATION + filename
        shutil.copyfile(thisFile, destination)

trainPath = target_folder + "/train"
print(trainPath)
validatePath = target_folder + "/validate"

existDataSetPth = os.path.exists(trainPath)
if existDataSetPth==False:
    os.mkdir(trainPath)

existDataSetPth = os.path.exists(validatePath)
if existDataSetPth==False:
    os.mkdir(validatePath)

for category in categories:
    trainDestPath = trainPath + "/" + category
    validateDestPath = validatePath + "/" + category

    if os.path.exists(trainDestPath)==False:
        os.mkdir(trainDestPath)
    if os.path.exists(validateDestPath)==False:
        os.mkdir(validateDestPath)

    sourePath = source_folder + "/" + category + "/"
    trainDestPath = trainDestPath +"/"
    validateDestPath = validateDestPath + "/"

    print("Copy from : "+sourePath+" to : " + trainDestPath + " and " +validateDestPath)

    split_data(sourePath,trainDestPath,validateDestPath,splitsize)
