
import cv2  
import numpy as np

LOW_MAX = 3
MEDIUM_MAX = 7
MIN_AREA=300
ROAD_POLYGON = [(0.51, 0.38), (0.60, 0.38), (0.76, 1.0), (0.39, 1.0)] #Defined polygon for road. Needs to be updated if another video is taken

#This function calculates the congestion on road based on low, medium and max ranges and returns the appropriate label.
def congestion_level(average):
    if average <= LOW_MAX:
        return "Low"
    elif average <= MEDIUM_MAX:
        return "Medium"
    return "High"

#Class to  call the congestion level function and assign label. Also, assign values to parameters using constructor.
class IntervalResult:
    def __init__(self, start_time, end_time, average_count):
        self.start_time = start_time
        self.end_time = end_time
        self.average_count = average_count
        self.level = congestion_level(average_count)

#Class cumulate the result for the entire report.
class TrafficReport:
    def __init__(self, video_path, interval_seconds):   #constructor to assign values to class parameters
        self.video_path = video_path
        self.interval_seconds = interval_seconds
        self.intervals = []

    def add_interval(self, start_time, end_time, counts):   # function to calculate average counts between start and end times.
        average = sum(counts) / len(counts)
        self.intervals.append(IntervalResult(start_time, end_time, average))

    def overall_level(self):        # function to calculate overall average count for the video
        averages = [r.average_count for r in self.intervals]
        return congestion_level(sum(averages) / len(averages))



def video_count(video_path, interval_seconds, show=True):       # fucntion that accepts path and interval duration. This will be called by both apps.
    video = cv2.VideoCapture(video_path)
    if not video.isOpened():    #return if video not opening
        return None
    subtractor = cv2.createBackgroundSubtractorMOG2()   
    brush = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))#setting up background subtractor to detect moving objects
    frame_number = 0    #set initial frame number as 0
    fps = video.get(cv2.CAP_PROP_FPS)   #calculate the FPS of the video
    if fps <= 0:        #default if fps is not calculated
        fps = 30
    frames_per_interval = int(fps * interval_seconds)   #calculate frames per interval
    report = TrafficReport(video_path, interval_seconds)    #setup empty report
    interval_counts = []    #list for counting the number of vehicles in each interval per frame. this will be used to count average for that interval
    while True: #loop to read frames until the video ends
        success, frame = video.read()   
        if not success:  #break loop if not able to read video
            break
        frame_number += 1   #count the number of frames for each iteration
        frame = cv2.resize(frame, (960, 540))   #resize the frame to remove unnecessary area 
        height, width = frame.shape[:2] #take only height and width characteristic, excluding color.
        points = np.array([(int(x * width), int(y * height)) for x, y in ROAD_POLYGON], np.int32)   #turn road polygon into pixels   
        
        mask = subtractor.apply(frame)  #gets a black and white picture of what is moving
        road_mask = np.zeros(mask.shape, np.uint8)  #blank image to draw road
        cv2.fillPoly(road_mask, [points], 255)  #fill the selected road area and colors it white
        mask = cv2.bitwise_and(mask, road_mask) #keep only moving objects within the road, thus showing them as white 
        _, mask = cv2.threshold(mask, 200, 255, cv2.THRESH_BINARY)  #increase brightness of pixels, remove grey shadows
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, brush)    #turns small white pixels (false detections) surrounded by black as black with 5,5 brush 
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, brush)   #turns small black pixels (missed detections) surrounded by white as white with 5,5 brush
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)    #outlines the white shapes
        vehicle_count = 0   #variable to count the number of vehicles
        for contour in contours:    #loop to count the number of outlines , i.e., vehicles
            if cv2.contourArea(contour) > MIN_AREA: #counts only for min area > 300 (to avoid false detections, can be changed from the top)
                x, y, w, h = cv2.boundingRect(contour)  #assigns values for rectangles formed for outlines
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)    #colors them green and displays
                vehicle_count += 1  #add 1 for every vehicle counted in the frame
        if frame_number > 30:   #for the background subtractor to learn the road area (1second)
            interval_counts.append(vehicle_count)   #append the counts in the list 
        if frame_number % frames_per_interval == 0 and interval_counts:     #saves every interval once complete
            start_time = len(report.intervals) * interval_seconds
            end_time = frame_number / fps
            report.add_interval(start_time, end_time, interval_counts)
            interval_counts = []
        cv2.putText(frame, "Vehicles: " + str(vehicle_count), (10, 30), #display vehicle count in red on top left   
        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        if report.intervals:    #displays the congestion label of the last interval as it is calculated one the interval is completed
            cv2.putText(frame, "Level: " + report.intervals[-1].level, (10, 65),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.polylines(frame, [points], True, (0, 255, 255), 2)
        if show:    #shows the windows of original and masked one. with early quit using Q and pause for 5s using SPACE keys.
            cv2.imshow("Original video", frame)
            cv2.imshow("Moving objects (mask)", mask)
            key = cv2.waitKey(30)
            if key == ord("q"):
                break
            elif key == ord(" "):
                cv2.waitKey(5000)     
    video.release()
    cv2.destroyAllWindows()
    
    if interval_counts: #make final report to return with all intervals.
        start_time = len(report.intervals) * interval_seconds
        report.add_interval(start_time, frame_number / fps, interval_counts)
    return report

#test block to run this module directly (not called by apps)
if __name__ == "__main__":  
    result = video_count("sampleVideo.mp4", 10)
    if result is None:
        print("Could not open the video.")
    else:
        for r in result.intervals:
            print(f"{r.start_time:.0f}s to {r.end_time:.0f}s: average {r.average_count:.1f}, {r.level}")
        if result.intervals:
            print("Overall:", result.overall_level())

    import cv2
    v = cv2.VideoCapture("sampleVideo.mp4")
    print("FPS:", v.get(cv2.CAP_PROP_FPS))
    print("Frames:", v.get(cv2.CAP_PROP_FRAME_COUNT))
    print("Length (s):", v.get(cv2.CAP_PROP_FRAME_COUNT) / v.get(cv2.CAP_PROP_FPS))