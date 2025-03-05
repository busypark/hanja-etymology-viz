import requests

# svg link에 포함된 svg파일의 이름 획득
def get_svg_filename(svg_link: str):
    response = requests.get(svg_link, stream=True)
    
    # Content-Disposition 헤더 확인
    content_disposition = response.headers.get('Content-Disposition')
    if content_disposition and 'filename=' in content_disposition:
        filename = content_disposition.split('filename=')[-1].strip('"')
        return filename

    # URL에서 파일 이름 추출 (백업 방법)
    from urllib.parse import urlparse
    parsed_url = urlparse(svg_link)
    filename = parsed_url.path.split("/")[-1]
    
    # 파일 확장자가 svg인지 확인
    if filename.lower().endswith('.svg'):
        return filename
    
    return None

# 링크로부터 svg파일 다운로드. filename은 지정할 경우 그대로 쓰고, 아니면 서버 지정 이름대로
def download_svg(svg_link: str, filename: str = None):
    svg_filename = get_svg_filename(svg_link) if filename == None else filename
    write_image = open(svg_filename, "wb")
    try:
        write_image.write(requests.get(svg_link, allow_redirects=True).content)
    finally:
        write_image.close()
        
    return svg_filename

# convert svg to png (import 'pyvips')
def svg_to_png(svg_filename: str, png_filename: str, px: int = 300, remove_svg: bool = False):
    from os import environ as os_environment
    os_environment['path'] = r'E:\For Programming\Python\libs\vips-dev-8.15\bin;' + os_environment['path']
    
    from pyvips import Image as pyvips_Image
    pyvips_image = pyvips_Image.thumbnail(svg_filename, px)
    pyvips_image.write_to_file(png_filename)

    if remove_svg:
        from os import remove as os_remove
        os_remove(svg_filename)

# binarize and resize (import 'PIL') -> 글자는 흑색, 배경은 백색으로, 워터마크도 제거
def binarize_resize_png(png_filename: str, resize: int = None):
    from PIL import Image as PIL_Image
    img = PIL_Image.open(png_filename)
    newdata = []
    for r in img.getdata():
        if r[0]+r[1]+r[2] < 382 and 128 < r[3]:
            newdata.append((0, 0, 0, 255))
        else:
            newdata.append((255, 255, 255, 255))
    img.putdata(newdata)
    
    if resize != None:
        if img.size[0] != resize or img.size[1] != resize:
            img = img.resize((resize, resize))
    
    img.convert('RGBA')
    img.save(png_filename, "PNG")
    img.close()

name = "心 해서"
svg_to_png(name+".svg", name+".png", 1000)
binarize_resize_png(name+".png")