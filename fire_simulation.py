# 작업장 평면에서 불, 연기, 스프링클러를 격자로 돌리고 GIF로 저장한다
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# 한 칸을 이 픽셀만큼 키워야 방과 문이 보인다
CELL_SIZE = 8
# 이 횟수만큼 번지게 한 뒤 GIF를 끝낸다
STEP_COUNT = 110
# 스프링클러가 물을 뿌리는 칸 반경이다
SPRAY_RADIUS = 3
# 반경 안 열이 이 값 이상이면 스프링클러를 켠다
HEAT_TO_START = 0.4
# 결과 GIF 파일 이름이다
GIF_PATH = "fire_simulation.gif"


def build_walls():
    # 26줄 42칸 바닥을 만들고 바깥 테두리를 벽으로 막는다
    wall = np.zeros((26, 42), dtype=bool)
    # 위아래 끝줄은 벽이라 불이 화면 밖으로 나가지 않는다
    wall[0, :] = wall[-1, :] = True
    # 좌우 끝줄도 같은 이유로 막는다
    wall[:, 0] = wall[:, -1] = True
    # 왼쪽 작업실 테두리다. 발화점을 이 안에 둔다
    wall[2, 2:14] = wall[9, 2:14] = True
    wall[2:10, 2] = wall[2:10, 13] = True
    # 오른쪽 창고 테두리다
    wall[2, 28:40] = wall[9, 28:40] = True
    wall[2:10, 28] = wall[2:10, 39] = True
    # 위층과 아래 홀을 나누는 복도 벽이다
    wall[14, 1:41] = True
    # 왼쪽과 오른쪽을 나누는 가운데 벽이다
    wall[2:15, 21] = True
    return wall


def open_doors(wall):
    # 문 칸만 벽을 지워 불과 연기가 복도로 나가게 한다
    doors = ((9, 8), (6, 13), (9, 33), (6, 28), (14, 8), (14, 33), (8, 21), (12, 21))
    for y, x in doors:
        # 이 칸은 통로라 벽으로 남기면 안 된다
        wall[y, x] = False
    return wall


def place_devices(shape):
    # 스프링클러가 달린 칸만 True로 표시한다
    sprinkler = np.zeros(shape, dtype=bool)
    for y, x in ((4, 4), (5, 33), (11, 10), (11, 32), (19, 20)):
        # 천장 살수 위치를 바닥 칸에 대응시킨다
        sprinkler[y, x] = True
    # 출구 칸만 True로 표시한다
    exit_mask = np.zeros(shape, dtype=bool)
    height, width = shape
    for y, x in ((1, 1), (1, width - 2), (height - 2, 1), (height - 2, width - 2)):
        # 네 모서리 안쪽을 대피 출구로 둔다
        exit_mask[y, x] = True
    return sprinkler, exit_mask


def make_fuel(wall, exit_mask):
    # 바닥은 탈 연료가 있고 벽은 없다
    fuel = np.ones(wall.shape, dtype=np.float32)
    # 벽 칸은 타지 않게 연료를 0으로 둔다
    fuel[wall] = 0
    # 출구는 구조물이라 연료를 조금만 둔다
    fuel[exit_mask] = 0.25
    return fuel


def make_heat(shape):
    # 처음에는 전부 차갑다
    heat = np.zeros(shape, dtype=np.float32)
    # 왼쪽 작업실에서 동쪽 문 가까운 칸을 발화점으로 둔다
    heat[7, 11] = 1
    return heat


def blank_grids(shape):
    # 연기, 물, 물줄기, 작동 기록은 0에서 시작한다
    return {
        "smoke": np.zeros(shape, dtype=np.float32),
        "wet": np.zeros(shape, dtype=np.float32),
        "spray": np.zeros(shape, dtype=np.float32),
        "used": np.zeros(shape, dtype=bool),
    }


def make_state():
    # 벽과 문을 만든 뒤 장치 위치를 올린다
    wall = open_doors(build_walls())
    sprinkler, exit_mask = place_devices(wall.shape)
    # 연료와 발화 열을 만든다
    fuel = make_fuel(wall, exit_mask)
    heat = make_heat(wall.shape)
    # 장치나 불이 벽과 겹치면 번짐이 막히므로 거절한다
    blocked = (wall & sprinkler).any() or (wall & exit_mask).any() or (wall & (heat > 0)).any()
    if blocked:
        raise ValueError("장치나 발화점이 벽과 겹친다")
    # 빈 격자 위에 평면과 발화 상태를 얹는다
    state = blank_grids(wall.shape)
    state["wall"] = wall
    state["fuel"] = fuel
    state["fuel0"] = fuel.copy()
    state["heat"] = heat
    state["sprinkler"] = sprinkler
    state["exit"] = exit_mask
    return state


def flow_to_neighbors(grid):
    # 한 칸 패딩해 화면 끝에서 반대편으로 이어지지 않게 한다
    padded = np.pad(grid, 1, mode="constant")
    # 위 칸 값을 같은 크기로 맞춘다
    up = padded[:-2, 1:-1]
    # 아래 칸 값을 같은 크기로 맞춘다
    down = padded[2:, 1:-1]
    # 왼쪽 칸 값을 같은 크기로 맞춘다
    left = padded[1:-1, :-2]
    # 오른쪽 칸 값을 같은 크기로 맞춘다
    right = padded[1:-1, 2:]
    # 네 방향 평균이라 불은 옆칸으로만 옮겨 붙는다
    return (up + down + left + right) * 0.25


def grow_heat(heat, fuel, wet, wall):
    # 옆칸에서 들어오는 열이다
    incoming = flow_to_neighbors(heat)
    # 젖은 칸과 연료가 없는 칸은 잘 붙지 않는다
    gained = incoming * 0.85 * fuel * (1 - 0.8 * wet)
    # 있던 열은 조금 식고, 젖었으면 더 식는다
    kept = heat * (0.9 - 0.15 * wet)
    # 1을 넘기면 색이 포화되므로 자른다
    grown = np.clip(kept + gained, 0, 1)
    # 연료가 떨어진 칸은 남은 열만 빨리 꺼지게 한다
    grown = np.where(fuel < 0.02, grown * 0.55, grown)
    # 벽은 열을 받지 않는다
    grown[wall] = 0
    return grown.astype(np.float32)


def burn_fuel(fuel, heat, wall):
    # 뜨거운 칸일수록 연료를 더 태운다
    burned = np.clip(fuel - heat * 0.03, 0, 1)
    # 벽 연료는 계속 0으로 둔다
    burned[wall] = 0
    return burned.astype(np.float32)


def drift_smoke(smoke, heat, wall):
    # 뜨거운 칸에서 연기가 생기고 기존 연기는 조금씩 옅어진다
    emitted = smoke * 0.88 + heat * 0.65
    # 사방으로 퍼뜨려 연기가 불보다 먼저 복도를 채우게 한다
    spread = emitted * 0.55 + flow_to_neighbors(emitted) * 1.15
    # 농도는 0에서 1까지만 쓴다
    spread = np.clip(spread, 0, 1)
    # 벽은 연기를 막는다
    spread[wall] = 0
    return spread.astype(np.float32)


def area_is_hot(heat, y, x):
    # 반경 사각형의 범위를 맵 안으로 자른다
    y0 = max(0, y - SPRAY_RADIUS)
    y1 = min(heat.shape[0], y + SPRAY_RADIUS + 1)
    x0 = max(0, x - SPRAY_RADIUS)
    x1 = min(heat.shape[1], x + SPRAY_RADIUS + 1)
    # 그 안 최고 열이 기준 이상이면 살수를 켠다
    return heat[y0:y1, x0:x1].max() >= HEAT_TO_START


def find_active(heat, sprinkler, already):
    # 한 번 켠 스프링클러는 바로 끄지 않고 유지한다
    active = already.copy()
    for y, x in np.argwhere(sprinkler):
        # 이미 켜진 자리는 다시 보지 않는다
        if active[y, x]:
            continue
        # 주변에 불이 오면 그 스프링클러를 켠다
        if area_is_hot(heat, int(y), int(x)):
            active[y, x] = True
    return active


def fill_spray(shape, active):
    # 물줄기가 닿는 칸을 1로 표시한다
    spray = np.zeros(shape, dtype=np.float32)
    for y, x in np.argwhere(active):
        # 각 스프링클러 반경을 맵 안으로 자른다
        y0 = max(0, int(y) - SPRAY_RADIUS)
        y1 = min(shape[0], int(y) + SPRAY_RADIUS + 1)
        x0 = max(0, int(x) - SPRAY_RADIUS)
        x1 = min(shape[1], int(x) + SPRAY_RADIUS + 1)
        # 반경 안은 물이 뿌려지는 칸이다
        spray[y0:y1, x0:x1] = 1
    return spray


def cool_with_spray(heat, smoke, wet, spray, wall):
    # 물줄기 칸의 열을 낮춘다
    cooled = heat * (1 - 0.28 * spray)
    # 물줄기 칸의 연기도 함께 가라앉힌다
    cleared = smoke * (1 - 0.22 * spray)
    # 물은 남고, 뿌리지 않는 칸은 천천히 마른다
    wetter = np.clip(wet * 0.96 + spray * 0.45, 0, 1)
    # 벽에는 열과 연기를 남기지 않는다
    cooled[wall] = 0
    cleared[wall] = 0
    return cooled.astype(np.float32), cleared.astype(np.float32), wetter.astype(np.float32)


def advance_state(state):
    # 옆칸으로 열을 옮긴 뒤 연료를 태운다
    heat = grow_heat(state["heat"], state["fuel"], state["wet"], state["wall"])
    fuel = burn_fuel(state["fuel"], heat, state["wall"])
    # 불에서 연기를 만들고 복도로 퍼뜨린다
    smoke = drift_smoke(state["smoke"], heat, state["wall"])
    # 주변이 뜨거워진 스프링클러를 켜고 그 기록을 남긴다
    active = find_active(heat, state["sprinkler"], state["used"])
    spray = fill_spray(heat.shape, active)
    # 뿌린 물로 열과 연기를 줄인다
    heat, smoke, wet = cool_with_spray(heat, smoke, state["wet"], spray, state["wall"])
    # 다음 스텝이 이 값을 쓰도록 상태에 넣는다
    state["heat"], state["fuel"], state["smoke"] = heat, fuel, smoke
    state["wet"], state["spray"], state["used"] = wet, spray, active
    return state


def paint_base(wall, exit_mask):
    # 바닥색으로 채운 뒤 벽과 출구만 덮는다
    picture = np.zeros(wall.shape + (3,), dtype=np.float32)
    # 바닥은 따뜻한 회색이라 불과 구분된다
    picture[:] = (96, 88, 78)
    # 벽은 어두운 남색이다
    picture[wall] = (42, 46, 58)
    # 출구는 녹색으로 남겨 대피 지점이 보이게 한다
    picture[exit_mask] = (46, 160, 90)
    return picture


def paint_fire(picture, heat):
    # 바닥색을 유지한 채 뜨거운 칸만 불색으로 바꾼다
    painted = picture.copy()
    # 약한 열은 바닥으로 두고 어느 정도 오른 칸만 불로 그린다
    mask = heat > 0.12
    level = heat[mask]
    # 약하면 빨강, 세면 노랑이라 불꽃처럼 보인다
    color = np.zeros((level.size, 3), dtype=np.float32)
    color[:, 0] = 255
    color[:, 1] = 30 + 210 * level
    color[:, 2] = 15 * level
    painted[mask] = color
    return painted


def paint_smoke(picture, smoke):
    # 연기 농도만큼 화면을 회색으로 섞는다
    alpha = np.clip(smoke, 0, 0.72)[..., None]
    gray = np.array([78, 80, 86], dtype=np.float32)
    # 완전히 덮지 않아 불빛이 연기 너머로 남는다
    return picture * (1 - alpha) + gray * alpha


def paint_water(picture, wet, spray):
    # 젖은 정도와 물줄기를 합쳐 파란 기의 세기를 만든다
    amount = np.clip(wet * 0.4 + spray * 0.35, 0, 0.55)[..., None]
    blue = np.array([50, 130, 220], dtype=np.float32)
    # 물색을 섞어 스프링클러가 뿌리는 범위를 보여 준다
    return picture * (1 - amount) + blue * amount


def paint_devices(picture, sprinkler, active, exit_mask):
    # 연기 위에 출구와 스프링클러를 다시 찍어 가리지 않게 한다
    marked = picture.copy()
    # 출구는 녹색 칸으로 고정한다
    marked[exit_mask] = (46, 180, 96)
    # 대기 중인 스프링클러는 남색 점이다
    marked[sprinkler] = (36, 96, 210)
    # 작동 중이면 밝은 하늘색으로 바꿔 구분한다
    marked[active] = (180, 235, 255)
    return marked


def compose_picture(state):
    # 바닥, 불, 연기, 물, 장치 순서로 한 장에 겹친다
    picture = paint_base(state["wall"], state["exit"])
    picture = paint_fire(picture, state["heat"])
    picture = paint_smoke(picture, state["smoke"])
    picture = paint_water(picture, state["wet"], state["spray"])
    picture = paint_devices(picture, state["sprinkler"], state["used"], state["exit"])
    return picture


def enlarge_cells(picture):
    # 한 칸을 픽셀 여러 개로 키워 방을 알아볼 수 있게 한다
    big = np.repeat(np.repeat(picture, CELL_SIZE, axis=0), CELL_SIZE, axis=1)
    # 색은 0에서 255 정수여야 이미지로 저장된다
    return np.clip(big, 0, 255).astype(np.uint8)


def burned_percent(state):
    # 처음 연료가 많던 바닥만 탄 비율의 기준으로 삼는다
    origin = state["fuel0"] > 0.8
    burned = origin & (state["fuel"] < 0.35)
    # 정수 퍼센트로 돌려 글씨에 바로 쓴다
    return int(round(100 * burned.sum() / origin.sum()))


def caption_text(step, state):
    # 스텝, 탄 비율, 켜진 스프링클러 수를 한 줄로 적는다
    count = int(state["used"].sum())
    ratio = burned_percent(state)
    return f"스텝 {step}   탄 바닥 {ratio}%   스프링클러 {count}대 작동"


def load_font():
    # 한글이 보이는 맑은 고딕을 쓰고, 없으면 기본 글꼴을 쓴다
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\malgun.ttf", 15)
    except OSError:
        return ImageFont.load_default()


def add_caption(image, text):
    # 그림 위에 글씨 칸을 붙여 지금 상황을 적는다
    bar_height = 28
    canvas = Image.new("RGB", (image.width, image.height + bar_height), (22, 24, 30))
    # 격자는 글씨 아래에 붙인다
    canvas.paste(image, (0, bar_height))
    draw = ImageDraw.Draw(canvas)
    # 흰 글씨로 스텝 정보를 적는다
    draw.text((8, 5), text, fill=(240, 240, 240), font=load_font())
    return canvas


def draw_frame(state, step):
    # 현재 상태를 한 프레임 이미지로 만든다
    picture = compose_picture(state)
    image = Image.fromarray(enlarge_cells(picture))
    return add_caption(image, caption_text(step, state))


def empty_reach(exit_mask):
    # 출구마다 열과 연기가 닿은 첫 스텝을 비워 둔다
    reached = {}
    for y, x in np.argwhere(exit_mask):
        reached[(int(y), int(x))] = {"heat": None, "smoke": None}
    return reached


def note_reach(reached, heat, smoke, step):
    # 기준을 넘는 첫 스텝만 남긴다
    for point, record in reached.items():
        y, x = point
        # 출구 열이 위험 기준에 처음 닿은 스텝이다
        if record["heat"] is None and heat[y, x] >= 0.25:
            record["heat"] = step
        # 출구 연기가 시야를 가리기 시작한 스텝이다
        if record["smoke"] is None and smoke[y, x] >= 0.3:
            record["smoke"] = step
    return reached


def save_gif(frames):
    # 첫 장 뒤에 나머지 프레임을 붙여 반복 GIF로 저장한다
    frames[0].save(
        GIF_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=90,
        loop=0,
    )


def print_report(state, reached):
    # 저장 위치와 마지막 탄 비율, 작동한 살수 수를 보여 준다
    print(f"저장: {GIF_PATH}")
    print(f"스텝 {STEP_COUNT}  탄 바닥 {burned_percent(state)}%  스프링클러 {int(state['used'].sum())}대 작동")
    for (y, x), record in reached.items():
        # 닿지 않은 항목은 없음으로 적는다
        heat_text = "없음" if record["heat"] is None else f"{record['heat']}스텝"
        smoke_text = "없음" if record["smoke"] is None else f"{record['smoke']}스텝"
        print(f"출구 ({y}, {x})  열 {heat_text}  연기 {smoke_text}")


def run_simulation():
    # 평면과 발화점을 만들고 출구 도달 기록을 연다
    state = make_state()
    reached = empty_reach(state["exit"])
    frames = []
    for step in range(1, STEP_COUNT + 1):
        # 한 스텝 번지게 한 뒤 출구 도달과 그림을 남긴다
        advance_state(state)
        note_reach(reached, state["heat"], state["smoke"], step)
        frames.append(draw_frame(state, step))
    # GIF로 저장하고 출구별 결과를 출력한다
    save_gif(frames)
    print_report(state, reached)
    return frames


if __name__ == "__main__":
    # 이 파일을 직접 실행할 때만 시뮬레이션을 돌린다
    run_simulation()
