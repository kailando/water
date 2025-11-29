from modules import moderngl
ctx = moderngl.create_context()
ctx.enable(moderngl.BLEND)
ctx.enable(moderngl.PROGRAM_POINT_SIZE)
ctx.blend_func = (moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA)
__all__ = ['ctx']