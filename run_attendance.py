# from deepface import DeepFace
# import cv2
# import pandas as pd
# import os
# from datetime import datetime

# # Path to your database folder
# db_path = "faces"
# model_name = "VGG-Face"
# detector_backend = "opencv"

# # Initialize attendance list
# attendance_file = "attendance.csv"
# if not os.path.exists(attendance_file):
#     df = pd.DataFrame(columns=["Name","    ", "Date","    ", "Time","    ", "Confidence"])
#     df.to_csv(attendance_file, index=False)

# # Load webcam
# cap = cv2.VideoCapture(0)

# print("🟢 Attendance system started... Press Q to exit.")
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     try:
#         # Save frame as temporary image
#         cv2.imwrite("temp.jpg", frame)

#         results = DeepFace.find(
#             img_path="temp.jpg",
#             db_path=db_path,
#             model_name=model_name,
#             detector_backend=detector_backend,
#             enforce_detection=False
#         )

#         if results and len(results[0]) > 0:
#             match = results[0].iloc[0]
#             identity = os.path.basename(os.path.dirname(match["identity"]))
#             confidence = 100 - match["distance"] * 100

#             now = datetime.now()
#             date = now.strftime("%Y-%m-%d")
#             time = now.strftime("%H:%M:%S")

#             df_existing = pd.read_csv(attendance_file)
#             already_marked = ((df_existing["Name"] == identity) & (df_existing["Date"] == date)).any()

#             if not already_marked:
#                 print(f"✅ Marked: {identity} at {time} with {confidence:.2f}% confidence")
#                 new_entry = pd.DataFrame([[identity, date, time, f"{confidence:.2f}%"]],
#                                          columns=["Name","    ", "Date", "    ","Time", "    ","Confidence"])
#                 new_entry.to_csv(attendance_file, mode='a', index=False, header=False)

#             cv2.putText(frame, f"{identity} ({confidence:.2f}%)", (50, 50),
#                         cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

#     except Exception as e:
#         print("No match found:", e)

#     cv2.imshow("Attendance System", frame)

#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         print("🛑 Attendance system stopped.")
#         break
# from deepface import DeepFace
# import cv2
# import pandas as pd
# import os
# from datetime import datetime

# # Settings
# db_path = "faces"  # Folder with face subfolders
# model_name = "VGG-Face"
# detector_backend = "opencv"
# attendance_file = "attendance.csv"
# confidence_threshold = 10.0  # Only mark attendance if confidence is high enough

# # Create faces folder if not exists
# if not os.path.exists(db_path):
#     os.makedirs(db_path)

# # Create attendance file if not exists
# if not os.path.exists(attendance_file):
#     df = pd.DataFrame(columns=["Name","    ", "Date","    " ,"Time", "    ","Confidence"])
#     df.to_csv(attendance_file, index=False)

# # Open webcam
# cap = cv2.VideoCapture(0)
# if not cap.isOpened():
#     print("Error: Could not open webcam.")
#     exit()

# print("🟢 Attendance system started... Press Q to exit.")

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         print("Error: Frame not captured.")
#         break

#     try:
#         # Use frame directly (faster than saving as image)
#         results = DeepFace.find(
#             img_path=frame,
#             db_path=db_path,
#             model_name=model_name,
#             detector_backend=detector_backend,
#             enforce_detection=False
#         )

#         if isinstance(results, list) and len(results) > 0 and not results[0].empty:
#             match = results[0].iloc[0]

#             if "identity" in match:
#                 identity = os.path.basename(os.path.dirname(match["identity"]))
#                 confidence = 100 - match["distance"] * 100

#                 if confidence >= confidence_threshold:
#                     now = datetime.now()
#                     date = now.strftime("%Y-%m-%d")
#                     time_str = now.strftime("%H:%M:%S")

#                     df_existing = pd.read_csv(attendance_file)
#                     already_marked = ((df_existing["Name"] == identity) & (df_existing["Date"] == date)).any()

#                     if not already_marked:
#                         print(f"✅ Marked: {identity} at {time_str} with {confidence:.2f}% confidence")
#                         new_entry = pd.DataFrame([[identity, date, time_str, f"{confidence:.2f}%"]],
#                                                  columns=["Name","    ", "Date","    ", "Time","    ", "Confidence"])
#                         new_entry.to_csv(attendance_file, mode='a', index=False, header=False)

#                     # Show result on frame
#                     cv2.putText(frame, f"{identity} ({confidence:.2f}%)", (50, 50),
#                                 cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

#     except Exception as e:
#         print("No match found:", e)

#     # Show webcam frame
#     cv2.imshow("Attendance System", frame)

#     # Exit if 'q' pressed
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         print("🛑 Attendance system stopped.")
#         break

# # Release and cleanup
# cap.release()
# cv2.destroyAllWindows()
# from deepface import DeepFace
# import cv2
# import pandas as pd
# import os
# from datetime import datetime

# # Settings
# db_path = "faces"  # Folder with face subfolders
# model_name = "VGG-Face"
# detector_backend = "opencv"
# attendance_file = "attendance.csv"
# confidence_threshold = 90.0  # Only mark attendance if confidence is high enough

# # Create faces folder if not exists
# if not os.path.exists(db_path):
#     os.makedirs(db_path)

# # Create attendance file if not exists
# if not os.path.exists(attendance_file):
#     df = pd.DataFrame(columns=["Name", "Date", "Time", "Confidence"])
#     df.to_csv(attendance_file, index=False)

# # Open webcam
# cap = cv2.VideoCapture(0)
# if not cap.isOpened():
#     print("Error: Could not open webcam.")
#     exit()

# print("🟢 Attendance system started... Press Q to exit.")

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         print("Error: Frame not captured.")
#         break

#     try:
#         # Use frame directly (faster than saving as image)
#         results = DeepFace.find(
#             img_path=frame,
#             db_path=db_path,
#             model_name=model_name,
#             detector_backend=detector_backend,
#             enforce_detection=False
#         )

#         if isinstance(results, list) and len(results) > 0 and not results[0].empty:
#             match = results[0].iloc[0]

#             if "identity" in match:
#                 identity = os.path.basename(os.path.dirname(match["identity"]))
#                 confidence = 100 - match["distance"] * 100

#                 if confidence >= confidence_threshold:
#                     now = datetime.now()
#                     date = now.strftime("%Y-%m-%d")
#                     time_str = now.strftime("%H:%M:%S")

#                     df_existing = pd.read_csv(attendance_file)
#                     already_marked = ((df_existing["Name"] == identity) & (df_existing["Date"] == date)).any()

#                     if not already_marked:
#                         print(f"✅ Marked: {identity} at {time_str} with {confidence:.2f}% confidence")
#                         new_entry = pd.DataFrame([[identity, date, time_str, f"{confidence:.2f}%"]],
#                                                  columns=["Name", "Date", "Time", "Confidence"])
#                         new_entry.to_csv(attendance_file, mode='a', index=False, header=False)

#                     # Show result on frame
#                     cv2.putText(frame, f"{identity} ({confidence:.2f}%)", (50, 50),
#                                 cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

#     except Exception as e:
#         print("No match found:", e)

#     # Show webcam frame
#     cv2.imshow("Attendance System", frame)

#     # Exit if 'q' pressed
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         print("🛑 Attendance system stopped.")
#         break

# # Release and cleanup
# cap.release()
# cv2.destroyAllWindows()
from deepface import DeepFace
import cv2
import pandas as pd
import os
from datetime import datetime

# Settings
db_path = "faces"  # Folder with face subfolders
model_name = "VGG-Face"
detector_backend = "opencv"
attendance_file = "attendance.csv"
confidence_threshold = 10.0  # Only mark attendance if confidence is high enough
temp_img_path = "temp.jpg"  # Temporary image for analysis

# Create faces folder if not exists
if not os.path.exists(db_path):
    os.makedirs(db_path)

# Create attendance file if not exists
if not os.path.exists(attendance_file):
    df = pd.DataFrame(columns=["Name", "Date", "Time", "Confidence"])
    df.to_csv(attendance_file, index=False)

# Open webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("🟢 Attendance system started... Press Q to exit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Frame not captured.")
        break

    # Save current frame as temporary image
    cv2.imwrite(temp_img_path, frame)

    try:
        # Perform face recognition using saved frame
        results = DeepFace.find(
            img_path=temp_img_path,
            db_path=db_path,
            model_name=model_name,
            detector_backend=detector_backend,
            enforce_detection=False
        )

        if isinstance(results, list) and len(results) > 0 and not results[0].empty:
            match = results[0].iloc[0]

            if "identity" in match:
                identity = os.path.basename(os.path.dirname(match["identity"]))
                confidence = 100 - match["distance"] * 100

                if confidence >= confidence_threshold:
                    now = datetime.now()
                    date = now.strftime("%Y-%m-%d")
                    time_str = now.strftime("%H:%M:%S")

                    df_existing = pd.read_csv(attendance_file)
                    already_marked = ((df_existing["Name"] == identity) & (df_existing["Date"] == date)).any()

                    if not already_marked:
                        print(f"✅ Marked: {identity} at {time_str} with {confidence:.2f}% confidence")
                        new_entry = pd.DataFrame([[identity, date, time_str, f"{confidence:.2f}%"]],
                                                 columns=["Name", "Date", "Time", "Confidence"])
                        new_entry.to_csv(attendance_file, mode='a', index=False, header=False)

                    # Show result on frame
                    cv2.putText(frame, f"{identity} ({confidence:.2f}%)", (50, 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    except Exception as e:
        print("No match found:", e)

    # Show webcam frame
    cv2.imshow("Attendance System", frame)

    # Exit if 'q' pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("🛑 Attendance system stopped.")
        break

# Release and cleanup
cap.release()
cv2.destroyAllWindows()

# Delete temp image
if os.path.exists(temp_img_path):
    os.remove(temp_img_path)
