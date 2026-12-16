def booklet_layout(content_pages):
    if content_pages % 4 == 0: return content_pages, 0
    for n in range(1,4):
        if (content_pages + n) % 4 == 0: return content_pages + n, n
    raise ValueError(f'Pages with content "{content_pages}" is not valid')