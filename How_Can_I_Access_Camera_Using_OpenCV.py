import cv2                                                     #--> Importing the library

print(cv2.__version__)                                         #--> Printing the version of the openCV library
cam = cv2.videoCapture(0)                                      #--> Creating object to access default camera (0 = first camera) 

while True:                                                    #--> Defining infinite loop
  ignore, frame = cam.read()                                   #--> cam.read() is a boolean that checks that image is captured successfully , ignore stores boolean result and frame stores the image
  
  cv2.imshow('Window',frame)                                   #--> Display the captured frame in the window named as 'Window' 
  cv2.moveWiindow('Window',0,0)                                #--> Move the window to top left corner of the screen (x=0, y=0)
  
  if cv2.waitKey(1) & 0xff == ord('q'):                        #--> for detecting that user press q and closing window 
    break

cam.release()                                                  #--> Release the camera resource
