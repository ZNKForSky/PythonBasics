"""
案例2：给定一个文件名,判断其尾部是否以".png"结尾,如果是,则打印"是PNG文件",否则打印"不是PNG文件"
例如:输入"logo.123.png",打印"是PNG文件"

注意：仅有“.png”这类字符串没有主文件名，按题意应判为“不是图片文件”。做法是要求最后一个「.」前面至少有一个字符。
"""
file_name = input("请输入一个文件名:")

# 最后一个点号必须在下标 1 及之后，即点前至少有一个字符（排除输入“.png”）
last_dot = file_name.rfind(".")
print(f"last_dot: {last_dot}")
has_basename = last_dot > 0

# 方式一：切片思路实现——先判断是否有主文件名，再判断尾部后缀（不必每个分支都写 has_basename）
# file_name[-4:] 表示从下标 -4 切到末尾；.jpeg 需取最后 5 个字符再与 ".jpeg" 比较
if has_basename:
    if file_name[-4:] == ".png":
        print("是PNG文件")
    elif file_name[-4:] == ".jpg":
        print("是JPG文件")
    elif file_name[-5:] == ".jpeg":
        print("是JPEG文件")
    elif file_name[-4:] == ".gif":
        print("是GIF文件")
    elif file_name[-4:] == ".bmp":
        print("是BMP文件")
    else:
        print("不是图片文件")
else:
    print("不是图片文件")

# 方式二：索引方式实现,即:通过rfind()找到最后1个.的索引,然后做操作.
rfind_index = file_name.rfind(".")
if rfind_index > 0:
    if file_name[rfind_index + 1:] == "png":
        print("是PNG文件")
    elif file_name[rfind_index + 1:] == "jpg":
        print("是JPG文件")
    elif file_name[rfind_index + 1:] == "jpeg":
        print("是JPEG文件")
    elif file_name[rfind_index + 1:] == "gif":
        print("是GIF文件")
    elif file_name[rfind_index + 1:] == "bmp":
        print("是BMP文件")
    else:
        print("不是图片文件")
else:
    print("不是图片文件")

# 方式三：endswith() 方法实现——结构同方式一：先 has_basename，再逐个后缀判断
if has_basename:
    if file_name.endswith(".png"):
        print("是PNG文件")
    elif file_name.endswith(".jpg"):
        print("是JPG文件")
    elif file_name.endswith(".jpeg"):
        print("是JPEG文件")
    elif file_name.endswith(".gif"):
        print("是GIF文件")
    elif file_name.endswith(".bmp"):
        print("是BMP文件")
    else:
        print("不是图片文件")
else:
    print("不是图片文件")