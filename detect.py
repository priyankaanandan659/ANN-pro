def blind(): 
    import cv2 
    import pyttsx3 
    import serial 
    engine = pyttsx3.init() 
    ser = serial.Serial(port='COM6', baudrate=9600) thres = 0.45 
    cap = cv2.VideoCapture(0) 
    cap.set(3,1280) 
    cap.set(4,720) 
    classNames= [] 
    classFile = 'coco.data' 
    with open(classFile,'rt') as f: 
    classNames = f.read().rstrip('\n').split('\n') 
     configPath = 'ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt.txt' 
    weightsPath = 'frozen_inference_graph.pb' 
    net = cv2.dnn_DetectionModel(weightsPath,configPath) 
    net.setInputSize(320,320) 
    net.setInputScale(1.0/ 127.5) 
    net.setInputMean((127.5, 127.5, 127.5)) 
    net.setInputSwapRB(True) 
 while True: 
        success,img = cap.read() 
       classIds, confs, bbox = net.detect(img,confThreshold=0.45) 
 if len(classIds) != 0: 
            for classId, confidence,box in  
            object_id=[classId-1] 
          
if object_id ==[0]: 
print(" person ") ser.write(b'C' cv2.rectangle(img, box, color=(0, 255, 0), 
thickness=2  cv2.putText(img, classNames[classId - 1], (box[0] + 10, 
box[1] + 30),cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2) 
cv2.putText(img, str(round(confidence * 100, 2)), (box[0] + 200, box[1] 
+ 30),cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2) 
print("person") 
engine.say("person detected") engine.runAndWait() 
from email.mime.multipart import MIMEMultipart 
from email.mime.text import MIMEText 
strFrom = 'shajiishupriyaa@gmail.com' 
strTo = 'shajiishupriyaa@gmail.com' 
msgRoot = MIMEMultipart('related') msgRoot['Subject'] = 'person 
detected' msgRoot['From'] = strFrom 
msgRoot['To'] = strTo msgRoot.preamble = 'This is a multi-part message 
in MIME format.' mail_message_Text = MIMEText("pedestrian  is 
detected") sending_image = open("person.jpg", 'rb') 
msgImage = MIMEImage(sending_image.read()) 
sending_image.close() 
msgImage.add_header('Content-ID', '<image1>') 
smtp.login('shajiishupriyaa@gmail.com', 'hsbw abpo ugwg hnui') 
print("mail id and password correct") 
smtp.sendmail(strFrom, strTo, msgRoot.as_string()) print("mail send") 
smtp.quit() 
cv2.imwrite("person.jpg", img) 
cv2.imshow("Output",img) 
cv2.waitKey(1)