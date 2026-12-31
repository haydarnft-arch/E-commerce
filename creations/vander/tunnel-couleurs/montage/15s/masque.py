import cv2,numpy as np
# découpe scooter+personnes : image moins décor vide
o=[]
for i,s in zip('123',(20,24,24)):
    a=cv2.imread(f'a{i}.jpg');p=cv2.imread(f'p{i}.jpg');b=cv2.imread(f'b{i}.jpg')
    d=np.abs(cv2.GaussianBlur(a,(0,0),1.2).astype(int)-cv2.GaussianBlur(p,(0,0),1.2)).max(2)
    e=np.abs(cv2.GaussianBlur(a,(0,0),1.2).astype(int)-cv2.GaussianBlur(b,(0,0),1.2)).max(2)
    m=((d>s)|(e>18)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(17,17)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)))
    n,l,q,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(q[1:,4])).astype(np.uint8)
    n,l,q,_=cv2.connectedComponentsWithStats(1-m)
    for k in range(1,n):
        if q[k,4]<9000:m[l==k]=1
    cv2.imwrite(f'm{i}.png',m*255);v=a.copy();v[m==0]=(60,200,60);o+=[v]
cv2.imwrite('mm.jpg',np.hstack(o))
