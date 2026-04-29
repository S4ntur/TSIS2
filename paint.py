import pygame
import datetime
from collections import deque

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Pygame Paint Extended")
    clock = pygame.time.Clock()
    
    canvas = pygame.Surface(screen.get_size())
    canvas.fill((0, 0, 0))
    
    thickness = 5 # Default medium
    color = (0, 0, 255) 
    tool = 'brush'      
    
    drawing = False
    start_pos = None
    last_pos = None
    
    is_typing = False
    text_input = ""
    text_pos = None
    font = pygame.font.SysFont(None, 36)
    
    shape_tools = ['rect', 'circle', 'square', 'right_tri', 'eq_tri', 'rhombus', 'line']
    
    while True:
        pressed = pygame.key.get_pressed()
        alt_held = pressed[pygame.K_LALT] or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
                
            # Handle Text Tool Input Hijack
            if is_typing:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        # Finalize text to canvas
                        if text_input:
                            txt_surface = font.render(text_input, True, color)
                            canvas.blit(txt_surface, text_pos)
                        is_typing = False
                        text_input = ""
                    elif event.key == pygame.K_ESCAPE:
                        is_typing = False
                        text_input = ""
                    elif event.key == pygame.K_BACKSPACE:
                        text_input = text_input[:-1]
                    else:
                        text_input += event.unicode
                continue 
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F4 and alt_held: return
                if event.key == pygame.K_ESCAPE: return
                
                # Save Canvas (Ctrl+S)
                if event.key == pygame.K_s and ctrl_held:
                    filename = f"canvas_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                    pygame.image.save(canvas, filename)
                    print(f"Canvas saved as {filename}")
                    continue
                
                # Tool selection
                if event.key == pygame.K_p: tool = 'brush'
                elif event.key == pygame.K_n: tool = 'pencil'
                elif event.key == pygame.K_l: tool = 'line' 
                elif event.key == pygame.K_e: tool = 'eraser'
                elif event.key == pygame.K_f: tool = 'fill' 
                elif event.key == pygame.K_x: tool = 'text'  
                elif event.key == pygame.K_r: tool = 'rect'
                elif event.key == pygame.K_c: tool = 'circle'
                elif event.key == pygame.K_s: tool = 'square'    
                elif event.key == pygame.K_t: tool = 'right_tri'  
                elif event.key == pygame.K_y: tool = 'eq_tri'    
                elif event.key == pygame.K_h: tool = 'rhombus' 
                
                elif event.key == pygame.K_F1: color = (255, 0, 0)     
                elif event.key == pygame.K_F2: color = (0, 255, 0)    
                elif event.key == pygame.K_F3: color = (0, 0, 255)    
                elif event.key == pygame.K_F4: color = (255, 255, 0)  
                elif event.key == pygame.K_F5: color = (0, 255, 255)   
                elif event.key == pygame.K_F6: color = (255, 0, 255)   
                elif event.key == pygame.K_F7: color = (255, 255, 255) 
                
                # Stroke Thickness
                elif event.key == pygame.K_1: thickness = 2   # Small
                elif event.key == pygame.K_2: thickness = 5   # Medium
                elif event.key == pygame.K_3: thickness = 10  # Large
                
                elif event.key == pygame.K_SPACE: canvas.fill((0, 0, 0))
            
            # Mouse Events
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Left click
                    if tool == 'text':
                        is_typing = True
                        text_pos = event.pos
                        text_input = ""
                    elif tool == 'fill':
                        flood_fill(canvas, event.pos, color)
                    else:
                        drawing = True
                        start_pos = event.pos
                        last_pos = event.pos
            
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1 and drawing: 
                    drawing = False
                    if start_pos:
                        if tool == 'line':
                            pygame.draw.line(canvas, color, start_pos, event.pos, thickness)
                        elif tool == 'rect':
                            draw_rectangle(canvas, color, start_pos, event.pos, thickness)
                        elif tool == 'circle':
                            draw_circle(canvas, color, start_pos, event.pos, thickness)
                        elif tool == 'square':
                            draw_square(canvas, color, start_pos, event.pos, thickness)
                        elif tool == 'right_tri':
                            draw_right_triangle(canvas, color, start_pos, event.pos, thickness)
                        elif tool == 'eq_tri':
                            draw_equilateral_triangle(canvas, color, start_pos, event.pos, thickness)
                        elif tool == 'rhombus':
                            draw_rhombus(canvas, color, start_pos, event.pos, thickness)
            
            if event.type == pygame.MOUSEMOTION:
                if drawing:
                    if tool == 'brush':
                        draw_continuous_brush(canvas, color, last_pos, event.pos, thickness)
                        last_pos = event.pos
                    elif tool == 'pencil':
                        pygame.draw.line(canvas, color, last_pos, event.pos, thickness)
                        last_pos = event.pos
                    elif tool == 'eraser':
                        draw_continuous_brush(canvas, (0, 0, 0), last_pos, event.pos, thickness)
                        last_pos = event.pos
        
        # Blit the permanent canvas onto the screen
        screen.blit(canvas, (0, 0))
        
        # Draw active shape previews
        if drawing and tool in shape_tools:
            current_pos = pygame.mouse.get_pos()
            if tool == 'line':
                pygame.draw.line(screen, color, start_pos, current_pos, thickness)
            elif tool == 'rect':
                draw_rectangle(screen, color, start_pos, current_pos, thickness)
            elif tool == 'circle':
                draw_circle(screen, color, start_pos, current_pos, thickness)
            elif tool == 'square':
                draw_square(screen, color, start_pos, current_pos, thickness)
            elif tool == 'right_tri':
                draw_right_triangle(screen, color, start_pos, current_pos, thickness)
            elif tool == 'eq_tri':
                draw_equilateral_triangle(screen, color, start_pos, current_pos, thickness)
            elif tool == 'rhombus':
                draw_rhombus(screen, color, start_pos, current_pos, thickness)
                
        # Draw text preview
        if is_typing:
            txt_surface = font.render(text_input + "|", True, color)
            screen.blit(txt_surface, text_pos)
            
        # Draw a cursor to show the current tool size
        mouse_pos = pygame.mouse.get_pos()
        cursor_color = (150, 150, 150) if tool == 'eraser' else color
        pygame.draw.circle(screen, cursor_color, mouse_pos, max(1, thickness//2), 1) 
        
        pygame.display.flip()
        clock.tick(60)


def flood_fill(surface, pos, fill_color):
    fill_color = fill_color[:3] 
    target_color = tuple(surface.get_at(pos)[:3])
    if target_color == fill_color: return
        
    width, height = surface.get_size()
    queue = deque([pos])
    visited = set([pos]) 
    
    while queue:
        x, y = queue.popleft()
        surface.set_at((x, y), fill_color)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height and (nx, ny) not in visited:
                if tuple(surface.get_at((nx, ny))[:3]) == target_color:
                    queue.append((nx, ny))
                    visited.add((nx, ny))

def draw_continuous_brush(surface, color, start, end, thickness):
    dx = start[0] - end[0]
    dy = start[1] - end[1]
    distance = max(abs(dx), abs(dy))
    
    if distance == 0:
        pygame.draw.circle(surface, color, start, thickness//2)
        return

    for i in range(distance):
        x = int(start[0] - float(i) / distance * dx)
        y = int(start[1] - float(i) / distance * dy)
        pygame.draw.circle(surface, color, (x, y), max(1, thickness//2))

def draw_rectangle(surface, color, start_pos, current_pos, thickness):
    x1, y1 = start_pos
    x2, y2 = current_pos
    rect = pygame.Rect(min(x1, x2), min(y1, y2), abs(x1 - x2), abs(y1 - y2))
    pygame.draw.rect(surface, color, rect, thickness)

def draw_circle(surface, color, start_pos, current_pos, thickness):
    dx = current_pos[0] - start_pos[0]
    dy = current_pos[1] - start_pos[1]
    distance = int((dx**2 + dy**2) ** 0.5)
    pygame.draw.circle(surface, color, start_pos, distance, thickness)

def draw_square(surface, color, start_pos, current_pos, thickness):
    x1, y1 = start_pos
    x2, y2 = current_pos
    side_length = max(abs(x2 - x1), abs(y2 - y1))
    sign_x = 1 if x2 >= x1 else -1
    sign_y = 1 if y2 >= y1 else -1
    rect = pygame.Rect(x1, y1, side_length * sign_x, side_length * sign_y)
    rect.normalize() 
    pygame.draw.rect(surface, color, rect, thickness)

def draw_right_triangle(surface, color, start_pos, current_pos, thickness):
    x1, y1 = start_pos
    x2, y2 = current_pos
    points = [(x1, y1), (x1, y2), (x2, y2)]
    pygame.draw.polygon(surface, color, points, thickness)

def draw_equilateral_triangle(surface, color, start_pos, current_pos, thickness):
    x1, y1 = start_pos
    x2, y2 = current_pos
    mid_x = (x1 + x2) / 2
    points = [(mid_x, y1), (x1, y2), (x2, y2)]
    pygame.draw.polygon(surface, color, points, thickness)

def draw_rhombus(surface, color, start_pos, current_pos, thickness):
    x1, y1 = start_pos
    x2, y2 = current_pos
    mid_x = (x1 + x2) / 2
    mid_y = (y1 + y2) / 2
    points = [(mid_x, y1), (x2, mid_y), (mid_x, y2), (x1, mid_y)]
    pygame.draw.polygon(surface, color, points, thickness)

main()