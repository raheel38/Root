import os
import cv2
import pathlib
import requests
from datetime import datetime


class ChangeDetection:
    result_prev = []
    HOST = 'http://127.0.0.1:8000'
    title = ''
    content = ''

    def __init__(self, names):
        self.result_prev = [0 for _ in range(len(names))]
        print("No authentication mode enabled — token skipped.")

    def add(self, names, detected_current, save_dir, image):
        self.title = ""
        self.text = ""
        change_flag = 0  # 변화 감지 플래그
        i = 0

        while i < len(self.result_prev):
            if self.result_prev[i] == 0 and detected_current[i] == 1:
                change_flag = 1
                self.title = names[i]
                self.text += names[i] + ","
            i += 1

        self.result_prev = detected_current[:]  # 객체 검출 상태 저장

        if change_flag == 1:
            self.send(save_dir, image)

    def send(self, save_dir, image):
        now = datetime.now()
        today = datetime.now()
        save_path = os.path.join(
    str(os.getcwd()),
    str(save_dir),
    'detected',
    str(today.year),
    str(today.month),
    str(today.day)
)
        pathlib.Path(save_path).mkdir(parents=True, exist_ok=True)

        full_path = save_path + '/{0}-{1}-{2}-{3}.jpg'.format(
            today.hour, today.minute, today.second, today.microsecond
        )

        dst = cv2.resize(image, dsize=(320, 240), interpolation=cv2.INTER_AREA)
        cv2.imwrite(full_path, dst)

        # No token header
        headers = {'Accept': 'application/json'}

        # Post Create
        data = {
            'title': self.title,
            'content': self.content,
            'created_date': now,
            'published_date': now,
        }

        files = [('image', open(full_path, 'rb'))]
        res = requests.post(self.HOST + '/api/posts/', data=data, files=files, headers=headers)
        print("📡 Response:", res.status_code, res.text)
