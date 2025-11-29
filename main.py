#!/usr/bin/env python3
# pyright: reportAttributeAccessIssue=false

from modules import *
# ----- SETTINGS -----
from consts import *
# ----- FILES -----
from vert_frag import *
# ----- Pygame window -----
from pgm import *
# ----- ModernGL context -----
from ctx import *
# ----- Buffers -----
from buf import *
# ----- Transform Feedback Shader -----
tf_prog = ctx.program(
    vertex_shader=tf_vert,
    varyings=('out_pos','out_vel')
)
# ----- Vertex Array Objects -----
vao1 = ctx.simple_vertex_array(tf_prog, vbo1, 'in_pos', 'in_vel')
vao2 = ctx.simple_vertex_array(tf_prog, vbo2, 'in_pos', 'in_vel')
# ----- Render Shader -----
render_prog = ctx.program(
    vertex_shader=render_vert,
    fragment_shader=render_frag
)
render_prog['point_size'].value = PARTICLE_RADIUS
# ----- Render Vertex Arrays -----
render_vao1 = ctx.simple_vertex_array(render_prog, vbo1, 'in_pos')
render_vao2 = ctx.simple_vertex_array(render_prog, vbo2, 'in_pos')
# ----- Ping-pong buffers -----
read_vao, write_vao = vao1, vao2
read_render, write_render = render_vao1, render_vao2
read_vbo, write_vbo = vbo1, vbo2
# ---- Functions -----
from funcs import *

# ----- Main Loop -----
running = True
while running:
    # Handle events and resizing
    running, SCREEN_WIDTH, SCREEN_HEIGHT, ctx = loop_events(pygame, SCREEN_WIDTH, SCREEN_HEIGHT, ctx)

    # ----- Transform Feedback (GPU physics) -----
    mouse_pos = np.array(pygame.mouse.get_pos(), dtype='f4')
    tf_prog['mouse'].value = tuple(mouse_pos) if pygame.mouse.get_pressed()[0] else (-1000.0, -1000.0)
    tf_prog['screen'].value = (SCREEN_WIDTH, SCREEN_HEIGHT)
    tf_prog['radius'].value = PARTICLE_RADIUS

    # Bind write buffer and perform TF
    write_vbo.bind_to_storage_buffer(0)
    read_vao.transform(write_vbo)

    # ----- Render -----
    loop_render(ctx, pygame, read_render, clock, FPS, moderngl)

    # Swap ping-pong buffers
    read_vao, write_vao = write_vao, read_vao
    read_render, write_render = write_render, read_render
    read_vbo, write_vbo = write_vbo, read_vbo

pygame.quit()
