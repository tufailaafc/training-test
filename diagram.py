import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def draw_box(ax, center, size, text, facecolor="#e8f4f8", text_kwargs=None, edgecolor="#2c3e50"):
    x, y = center
    width, height = size
    lower_left = (x - width / 2, y - height / 2)
    box = FancyBboxPatch(
        lower_left,
        width,
        height,
        boxstyle="round,pad=0.02,rounding_size=0.025",
        linewidth=2,
        edgecolor=edgecolor,
        facecolor=facecolor,
        mutation_aspect=1,
    )
    ax.add_patch(box)
    if text_kwargs is None:
        text_kwargs = {}
    ax.text(x, y, text, ha="center", va="center", **text_kwargs)
    return box


def connect(ax, parent_center, parent_size, child_center, child_size, color="#2c3e50"):
    px, py = parent_center
    pw, ph = parent_size
    cx, cy = child_center
    cw, ch = child_size
    ax.annotate(
        "",
        xy=(cx, cy + ch / 2),
        xytext=(px, py - ph / 2),
        arrowprops=dict(arrowstyle="-", lw=1.6, color=color, shrinkA=2, shrinkB=2),
    )


def main():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
    })

    fig, ax = plt.subplots(figsize=(12, 7))
    fig.patch.set_facecolor("#f7fbff")
    ax.set_facecolor("#f7fbff")

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    title_kwargs = dict(fontsize=14, fontweight="bold", color="#1a3c5a")
    subtitle_kwargs = dict(fontsize=11, color="#1a3c5a", fontweight="bold")
    caption_kwargs = dict(fontsize=10, color="#1a3c5a")

    boxes = {}

    boxes["top"] = ((0.5, 0.9), (0.55, 0.1))
    draw_box(
        ax,
        boxes["top"][0],
        boxes["top"][1],
        "Robots in Livestock and\nMeat Production",
        facecolor="#d4ecff",
        text_kwargs=title_kwargs,
    )

    second_level = {
        "fixed": ((0.2, 0.68), (0.28, 0.09)),
        "mobile": ((0.5, 0.68), (0.28, 0.09)),
        "mobots": ((0.8, 0.68), (0.28, 0.09)),
    }

    draw_box(
        ax,
        second_level["fixed"][0],
        second_level["fixed"][1],
        "Fixed Manipulators\n🤖",
        facecolor="#fef3cd",
        text_kwargs=subtitle_kwargs,
    )
    draw_box(
        ax,
        second_level["mobile"][0],
        second_level["mobile"][1],
        "Mobile Robots\n🚜",
        facecolor="#d5f5e3",
        text_kwargs=subtitle_kwargs,
    )
    draw_box(
        ax,
        second_level["mobots"][0],
        second_level["mobots"][1],
        "Mobile Manipulators\n(Mobots)\n🤝",
        facecolor="#fbe6ef",
        text_kwargs=subtitle_kwargs,
    )

    connect(ax, boxes["top"][0], boxes["top"][1], second_level["fixed"][0], second_level["fixed"][1])
    connect(ax, boxes["top"][0], boxes["top"][1], second_level["mobile"][0], second_level["mobile"][1])
    connect(ax, boxes["top"][0], boxes["top"][1], second_level["mobots"][0], second_level["mobots"][1])

    fixed_children = {
        "industrial": ((0.2, 0.48), (0.25, 0.08)),
        "cobots": ((0.2, 0.34), (0.25, 0.08)),
    }
    draw_box(
        ax,
        fixed_children["industrial"][0],
        fixed_children["industrial"][1],
        "Industrial Robots\n🏭",
        facecolor="#fff5d6",
        text_kwargs=caption_kwargs,
    )
    draw_box(
        ax,
        fixed_children["cobots"][0],
        fixed_children["cobots"][1],
        "Collaborative Robots\n(Cobots)\n🧑\u200d🤝\u200d🧑",
        facecolor="#fff5d6",
        text_kwargs=caption_kwargs,
    )

    connect(ax, second_level["fixed"][0], second_level["fixed"][1], fixed_children["industrial"][0], fixed_children["industrial"][1])
    connect(ax, second_level["fixed"][0], second_level["fixed"][1], fixed_children["cobots"][0], fixed_children["cobots"][1])

    mobile_children = {
        "ugv": ((0.35, 0.48), (0.22, 0.08)),
        "uav": ((0.5, 0.48), (0.22, 0.08)),
        "legged": ((0.65, 0.48), (0.22, 0.08)),
    }

    draw_box(
        ax,
        mobile_children["ugv"][0],
        mobile_children["ugv"][1],
        "Uncrewed Ground Vehicles\n(UGVs)\n🚜",
        facecolor="#dcf8e8",
        text_kwargs=caption_kwargs,
    )
    draw_box(
        ax,
        mobile_children["uav"][0],
        mobile_children["uav"][1],
        "Uncrewed Aerial Vehicles\n(UAVs)\n🚁",
        facecolor="#dcf8e8",
        text_kwargs=caption_kwargs,
    )
    draw_box(
        ax,
        mobile_children["legged"][0],
        mobile_children["legged"][1],
        "Legged Robots\n🐕\u200d🦺",
        facecolor="#dcf8e8",
        text_kwargs=caption_kwargs,
    )

    connect(ax, second_level["mobile"][0], second_level["mobile"][1], mobile_children["ugv"][0], mobile_children["ugv"][1])
    connect(ax, second_level["mobile"][0], second_level["mobile"][1], mobile_children["uav"][0], mobile_children["uav"][1])
    connect(ax, second_level["mobile"][0], second_level["mobile"][1], mobile_children["legged"][0], mobile_children["legged"][1])

    ugv_children = {
        "wheeled": ((0.3, 0.32), (0.18, 0.07)),
        "tracked": ((0.4, 0.32), (0.18, 0.07)),
    }
    draw_box(
        ax,
        ugv_children["wheeled"][0],
        ugv_children["wheeled"][1],
        "Wheeled",
        facecolor="#eefcf4",
        text_kwargs=dict(fontsize=10, color="#1a3c5a"),
    )
    draw_box(
        ax,
        ugv_children["tracked"][0],
        ugv_children["tracked"][1],
        "Tracked",
        facecolor="#eefcf4",
        text_kwargs=dict(fontsize=10, color="#1a3c5a"),
    )

    connect(ax, mobile_children["ugv"][0], mobile_children["ugv"][1], ugv_children["wheeled"][0], ugv_children["wheeled"][1])
    connect(ax, mobile_children["ugv"][0], mobile_children["ugv"][1], ugv_children["tracked"][0], ugv_children["tracked"][1])

    uav_children = {
        "rotary": ((0.46, 0.32), (0.18, 0.07)),
        "fixed": ((0.54, 0.32), (0.18, 0.07)),
    }

    draw_box(
        ax,
        uav_children["rotary"][0],
        uav_children["rotary"][1],
        "Rotary-Wing",
        facecolor="#eefcf4",
        text_kwargs=dict(fontsize=10, color="#1a3c5a"),
    )
    draw_box(
        ax,
        uav_children["fixed"][0],
        uav_children["fixed"][1],
        "Fixed-Wing",
        facecolor="#eefcf4",
        text_kwargs=dict(fontsize=10, color="#1a3c5a"),
    )

    connect(ax, mobile_children["uav"][0], mobile_children["uav"][1], uav_children["rotary"][0], uav_children["rotary"][1])
    connect(ax, mobile_children["uav"][0], mobile_children["uav"][1], uav_children["fixed"][0], uav_children["fixed"][1])

    ax.text(
        0.5,
        0.08,
        "Icons provide quick visual cues for each category while the color palette\n"
        "groups related technologies for clarity.",
        ha="center",
        va="center",
        fontsize=10,
        color="#1a3c5a",
    )

    plt.tight_layout()
    fig.savefig("robotics_taxonomy.png", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    main()
