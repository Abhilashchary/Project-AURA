"""Calibrated single-image ArUco observation; no actuator interface."""
import argparse,json,math

def main():
    import cv2 as cv
    import numpy as np
    p=argparse.ArgumentParser();p.add_argument('--make-marker');p.add_argument('--calibration');p.add_argument('--image');p.add_argument('--side-m',type=float,default=.1);a=p.parse_args()
    dictionary=cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_50)
    if a.make_marker:
        m=cv.aruco.generateImageMarker(dictionary,7,600);m=cv.copyMakeBorder(m,60,60,60,60,cv.BORDER_CONSTANT,value=255)
        if not cv.imwrite(a.make_marker,m):raise SystemExit('Could not write marker')
        return
    if not a.image or not a.calibration or not 0<a.side_m<=1:p.error('Supply image, calibration and positive marker side')
    im=cv.imread(a.image)
    if im is None:raise SystemExit('Image unavailable')
    cal=json.load(open(a.calibration));K=np.array(cal['matrix'],dtype=float);D=np.array(cal['distortion'],dtype=float)
    if K.shape!=(3,3) or not np.isfinite(K).all() or not np.isfinite(D).all() or K[0,0]<=0 or K[1,1]<=0:raise SystemExit('Invalid calibration')
    corners,ids,_=cv.aruco.ArucoDetector(dictionary).detectMarkers(im)
    matches=[] if ids is None else [i for i,v in enumerate(ids.ravel()) if v==7]
    if len(matches)!=1:print(json.dumps({'valid':False,'reason':'target absent or ambiguous'}));return
    h=a.side_m/2;obj=np.array([[-h,h,0],[h,h,0],[h,-h,0],[-h,-h,0]],dtype=float)
    img=corners[matches[0]].reshape(4,2).astype(float)
    ok,r,t=cv.solvePnP(obj,img,K,D,flags=cv.SOLVEPNP_IPPE_SQUARE)
    if not ok or not np.isfinite(t).all() or t[2,0]<=0:print(json.dumps({'valid':False,'reason':'pose unavailable'}));return
    projected,_=cv.projectPoints(obj,r,t,K,D);err=float(np.sqrt(np.mean(np.sum((projected.reshape(4,2)-img)**2,axis=1))))
    if err>3:print(json.dumps({'valid':False,'reason':'reprojection error','error_px':err}));return
    x,y,z=t.ravel();print(json.dumps({'valid':True,'target_id':7,'range_m':math.hypot(x,z),'bearing_deg':math.degrees(math.atan2(x,z)),'error_px':err,'note':'camera right positive; bench estimate only'}))
if __name__=='__main__':main()
