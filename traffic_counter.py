import cv2
import numpy as np

class LaneCounter:

    def __init__(self, polygon_points):

        self.polygon = np.array(polygon_points, np.int32)
        self.vehicle_count = 0

    def draw_lane(self, frame):

        cv2.polylines(
            frame,
            [self.polygon],
            True,
            (255,0,0),
            3
        )

    def count_vehicles(self, frame, vehicles):

        count = 0

        for v in vehicles:

            x1,y1,x2,y2 = v["bbox"]

            cx = int((x1+x2)/2)
            cy = int((y1+y2)/2)

            inside = cv2.pointPolygonTest(
                self.polygon,
                (cx,cy),
                False
            )

            if inside >= 0:

                count += 1

                cv2.circle(
                    frame,
                    (cx,cy),
                    5,
                    (0,0,255),
                    -1
                )

        self.vehicle_count = count

        return count