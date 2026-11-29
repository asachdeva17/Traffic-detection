# Traffic-detection
Take a sample video and count the number of vehicles on the road to categorize the traffic as low, medium or high.
Developed in a text-based app as well as Graphical User Interface app

## How it works
1. Defined maximums for low, medium and high levels.
2. Defined min area to be categorized as vehicle.
3. Defined a road polygon with top-left, top-righ, bottom-left, bottom-right coordintes. (This needs to be updated in case any other video is taken to match the road area resp)
4. Video is read frame by frame and the non moving pixels are recognised as the road while the moving pixels with area>min_area are vehicles.
5. The mask is cleaned in three steps: cv2.threshold turns grey shadow pixels black, keeping only bright moving objects
6. cv2.morphologyEx with MORPH_OPEN removes small specks and thin lines such as lane markings and cv2.morphologyEx with MORPH_CLOSE fills small gaps inside vehicles so each one becomes a single solid shape.
7. Counts are averaged for each frame during the interval length.
8. Average counts are then compared against low, medium, max values and then results labeled.

There are 2 applications
1. *CLI APP* Text base application that runs on command line (cli_app.py)
2. *GUI APP* Tkinter based app with buttons and dialog box (gui_app.py)

## Requirements
- Python 3 or newer
- OpenCV, tkinter and numpy directories

## How to run
Put a traffic video in the project folder, then run:
- "py cli_app.py" for text version
- "py gui_app.py" for GUI version

In both apps, choose a video and enter an interval in seconds (for example 5).
While the video plays, press 'Q' to stop early or SPACE key to pause for 5 seconds.

## Limitations
- Currently the road polygon coordinates are fixed but these should be changed provided any different video is used.
- Minimum area is specified as 300 so smaller vehicles could be potentially excluded
- Steady camera footage needed

## Gen AI Acknowledgement 
Gen AI has been used as reviewer and for Git and GitHub assistance.

## Video source
** sampleVideo sourced from https://www.pexels.com/@seyhmuskino/ **

## Author and Module
Aman Sachdeva, Foundations of Programming and Software Engineering [CSC-44102-2026-SEM1-A]



