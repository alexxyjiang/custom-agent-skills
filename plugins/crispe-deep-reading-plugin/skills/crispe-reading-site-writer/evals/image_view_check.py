"""Check real image geometry, pixel-mode reachability and focus, not just modal.open.
检查真实图像几何、像素模式边界可达性和焦点，不只判断弹窗已打开。
"""


def check_image_view(page, zoom):
    zoom.click()
    viewer = page.locator("#image-view")
    assert viewer.evaluate("e=>e.open"), "image viewer did not open"
    page.wait_for_function("(()=>{const i=document.querySelector('#image-view img');return i.complete&&i.naturalWidth>0})()")
    image = viewer.locator("img")
    source = zoom.locator("img")
    assert image.evaluate("e=>e.currentSrc") == source.evaluate("e=>e.currentSrc"), "viewer replaced the original with a preview"
    assert viewer.get_attribute("data-image-mode") == "fit", "viewer must start with the entire image fitted"
    issues = page.evaluate("""() => {
      const d=document.querySelector('#image-view'), v=d.querySelector('.image-viewport'), i=v.querySelector('img');
      const a=d.getBoundingClientRect(), b=v.getBoundingClientRect(), c=i.getBoundingClientRect(), k=d.querySelector('.close').getBoundingClientRect();
      const issues=[];
      if(a.left<0||a.top<0||a.right>innerWidth+1||a.bottom>innerHeight+1)issues.push('dialog outside viewport');
      if(d.scrollWidth>d.clientWidth+1||d.scrollHeight>d.clientHeight+1)issues.push('dialog overflow');
      if(v.scrollWidth>v.clientWidth+1||v.scrollHeight>v.clientHeight+1)issues.push('fit mode scrolls/crops original');
      if(c.left<b.left-1||c.top<b.top-1||c.right>b.right+1||c.bottom>b.bottom+1)issues.push('fit image outside view');
      if(Math.abs(c.width/c.height-i.naturalWidth/i.naturalHeight)>.02)issues.push('image box aspect ratio changed');
      if(k.top<0||k.right>innerWidth||k.bottom>innerHeight)issues.push('close control inaccessible');
      return issues;
    }""")
    assert not issues, str(issues)
    for scale in ("1", "2"):
        viewer.locator("#image-scale").select_option(scale)
        metrics = page.evaluate("""() => {
          const d=document.querySelector('#image-view'),v=d.querySelector('.image-viewport'),i=v.querySelector('img');
          v.scrollLeft=v.scrollWidth;v.scrollTop=v.scrollHeight;
          const b=v.getBoundingClientRect(),c=i.getBoundingClientRect();
          return {width:c.width,height:c.height,naturalWidth:i.naturalWidth,naturalHeight:i.naturalHeight,
            rightReachable:c.right<=b.right+1,bottomReachable:c.bottom<=b.bottom+1,dialogOverflow:d.scrollWidth>d.clientWidth+1};
        }""")
        assert abs(metrics["width"] - metrics["naturalWidth"] * int(scale)) < 1
        assert abs(metrics["height"] - metrics["naturalHeight"] * int(scale)) < 1
        assert metrics["rightReachable"] and metrics["bottomReachable"] and not metrics["dialogOverflow"], str(metrics)
    viewer.locator("#image-scale").select_option("fit")
    page.keyboard.press("Escape")
    assert not viewer.evaluate("e=>e.open")
    assert zoom.evaluate("e=>e===document.activeElement"), "closing image viewer lost trigger focus"
