import os
base_dir = os.path.dirname(__file__)
with open(os.path.join(base_dir, "tf_prog/vshader.vert")) as f:
    tf_vert = f.read()
with open(os.path.join(base_dir, "render_prog/vshader.vert"), "rt") as f:
    render_vert = f.read()
with open(os.path.join(base_dir, "render_prog/fshader.frag"), "rt") as f:
    render_frag = f.read()
__all__ = ['tf_vert', 'render_vert', 'render_frag']