from ctx import ctx
from part_data import particle_data
vbo1 = ctx.buffer(particle_data.tobytes())
vbo2 = ctx.buffer(reserve=particle_data.nbytes)  # empty buffer for transform feedback