# pyright: standard

def loop_render(ctx, pygame, read_render, clock, FPS, moderngl):
    ctx.clear(0.0, 0.0, 0.0, 1.0)
    read_render.render(moderngl.POINTS)
    pygame.display.flip()
    clock.tick(FPS)

def loop_resize(pygame, ctx, SCREEN_WIDTH, SCREEN_HEIGHT, event):
    if event.type == pygame.VIDEORESIZE:
        width, height = event.size
        pygame.display.set_mode((width, height), pygame.OPENGL | pygame.DOUBLEBUF | pygame.RESIZABLE)
        ctx.viewport = (0, 0, width, height)
        return width, height, ctx
    return SCREEN_WIDTH, SCREEN_HEIGHT, ctx


def loop_close(pygame, event):
    return event.type != pygame.QUIT

def loop_events(pygame, SCREEN_WIDTH, SCREEN_HEIGHT, ctx):
    lc = True
    lr = (SCREEN_WIDTH, SCREEN_HEIGHT, ctx)
    for event in pygame.event.get():
        lc=loop_close(pygame, event)
        if not lc:
            exit()
        lr=loop_resize(pygame, ctx, SCREEN_WIDTH, SCREEN_HEIGHT, event)
    return lc, *lr