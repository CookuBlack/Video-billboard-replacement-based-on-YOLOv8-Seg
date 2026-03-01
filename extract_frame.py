import cv2
import os


def extract_frames(video_path, output_dir, sample_interval=10):
    """
    抽帧：每sample_interval帧抽1帧（避免帧冗余），保存为图片
    :param video_path: 视频路径
    :param output_dir: 帧保存目录
    :param sample_interval: 抽帧间隔（比如每10帧抽1帧，1分钟视频≈600帧，抽60帧）
    """
    os.makedirs(output_dir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    frame_idx = 0
    saved_idx = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        # 按间隔抽帧
        if frame_idx % sample_interval == 0:
            frame_path = os.path.join(output_dir, f"{os.path.basename(video_path)[:-4]}_{saved_idx:04d}.jpg")
            cv2.imwrite(frame_path, frame)
            saved_idx += 1
        frame_idx += 1

    cap.release()
    print(f"抽帧完成，共保存{saved_idx}帧到{output_dir}")


def get_all_filenames_in_folder(folder_path):
    """
    读取指定文件夹下的所有文件名称，返回文件名称列表
    """
    # 检查传入的路径是否存在
    if not os.path.exists(folder_path):
        print(f"错误：路径 '{folder_path}' 不存在！")
        return []

    # 检查传入的路径是否是文件夹
    if not os.path.isdir(folder_path):
        print(f"错误：'{folder_path}' 不是一个有效的文件夹！")
        return []

    # 初始化文件名称列表
    file_names = []

    # 遍历文件夹内的所有条目（文件+文件夹）
    for entry in os.listdir(folder_path):
        # 拼接完整路径，用于判断是否为文件
        entry_full_path = os.path.join(folder_path, entry)
        # 仅将「文件」的名称加入列表（排除文件夹）
        if os.path.isfile(entry_full_path):

            file_names.append(os.path.splitext(entry)[0])

    return file_names

# 对每个视频抽帧
file_names = get_all_filenames_in_folder("datasets/origin")
for name in file_names:
    extract_frames(f"datasets/origin/{name}.mp4", f"datasets/raw_frames/{name}", sample_interval=32)
# extract_frames("basketball_01.mp4", "dataset/raw_frames/basketball", sample_interval=10)
# extract_frames("street_01.mp4", "dataset/raw_frames/street", sample_interval=10)