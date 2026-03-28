import cv2
import matplotlib.pyplot as plt

image_path="gojo pfp.webp"
image=cv2.imread(image_path)

image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

height,width,_=image_rgb.shape

r_w,r_h=150,150
top=(20,20)
bottom=(top[0]+r_w,top[1]+r_h)
cv2.rectangle(image_rgb,top,bottom,(51,255,255),-1)

c_x=top[0]+r_w//2
c_y=top[1]+r_h//2
cv2.circle(image_rgb,(c_x,c_y),20,(245,255,255),-1)

cv2.line(image_rgb,(c_x,c_y),(250,1200),(67,167,177),20)

cv2.putText(image_rgb,"Subscribe to @ItsAspect11",(top[0],top[1]+210),cv2.FONT_HERSHEY_COMPLEX,3,(255,255,255),10,cv2.LINE_AA)

cv2.arrowedLine(image_rgb,(width-50,20),(width-50,height-20),(255,255,0),3,tipLength=1)
plt.figure(figsize=(12,8))
plt.imshow(image_rgb)
plt.title("annotated image")
plt.show()
