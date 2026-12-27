"""SVG-based 2D views of the same robotic-arm geometry."""
import math


def project_point(point, base_angle, view):
    """Project XYZ onto the side, top or isometric plane."""
    x, y, z = point
    if view == "side":
        angle = math.radians(base_angle)
        return x * math.cos(angle) + y * math.sin(angle), z
    if view == "top":
        return x, y
    if view == "iso":
        return (x - y) / math.sqrt(2), (2*z - x - y) / math.sqrt(6)
    raise ValueError(f"Unknown projection: {view}")


def draw_robot_2d(robot, view, automation=None):
    """Use Plotly Scatter (SVG) instead of WebGL."""
    import plotly.graph_objects as go
    from main import RoboticArm

    def project(p):
        return project_point(p, robot.base_angle, view)

    positions = robot.joint_positions()
    points = [project(p) for p in positions]
    fig = go.Figure()
    for i, color in enumerate(("#64748b", "#f59e0b", "#f59e0b")):
        a, b = points[i:i + 2]
        fig.add_trace(go.Scatter(
            x=[a[0], b[0]], y=[a[1], b[1]], mode="lines",
            line=dict(color=color, width=12), hoverinfo="skip", showlegend=False,
        ))
    fig.add_trace(go.Scatter(
        x=[p[0] for p in points], y=[p[1] for p in points],
        mode="markers+text", name="Gelenke",
        marker=dict(size=[14, 14, 14, 17], color=["#64748b", "#64748b", "#64748b", "#22c55e"],
                    line=dict(color="#334155", width=2)),
        text=["Basis", "Schulter", "Ellenbogen", "TCP"] if view != "top"
             else ["", "Basis / Schulter", "Ellenbogen", "TCP"],
        textposition="top center", customdata=positions,
        hovertemplate="%{text}<br>X: %{customdata[0]:.1f} cm<br>Y: %{customdata[1]:.1f} cm<br>Z: %{customdata[2]:.1f} cm<extra></extra>",
        showlegend=False,
    ))
    x, y, z = robot.end_effector
    angle = math.radians(robot.base_angle)
    gap = 3 if robot.gripper_closed else 12
    for side in (-1, 1):
        fx = x - side * gap * math.sin(angle)
        fy = y + side * gap * math.cos(angle)
        fingers = [project(p) for p in [(x, y, z), (fx, fy, z), (fx, fy, z - 10)]]
        fig.add_trace(go.Scatter(
            x=[p[0] for p in fingers], y=[p[1] for p in fingers],
            mode="lines", line=dict(color="#22c55e", width=5),
            hoverinfo="skip", showlegend=False,
        ))

    if automation is not None:
        model = RoboticArm()
        model.set_angles(*automation.place)
        px, py, pz = model.end_effector
        for position, label, color, symbol in (
            (automation.pick_position(), "Abholstation", "#3b82f6", "diamond-open"),
            ((px, py, pz - 10), "Zielstation", "#22c55e", "diamond-open"),
            (automation.object_position, "Werkstück", "#ef4444", "square"),
        ):
            u, v = project(position)
            fig.add_trace(go.Scatter(
                x=[u], y=[v], mode="markers", name=label,
                marker=dict(size=14, color=color, symbol=symbol, line=dict(width=2)),
                hovertemplate=label + "<extra></extra>",
            ))

    side_view = view == "side"
    iso_view = view == "iso"
    fig.update_layout(
        height=520, margin=dict(l=20, r=20, t=35, b=35),
        uirevision=view, showlegend=automation is not None,
        legend=dict(orientation="h", y=1.05, x=0),
        xaxis=dict(title="Radialposition (cm)" if side_view else "Projektionsachse U (cm)" if iso_view else "X (cm)", range=[-225, 225] if iso_view else [-205, 205], zeroline=True),
        yaxis=dict(title="Z (cm)" if side_view else "Projektionsachse V (cm)" if iso_view else "Y (cm)",
                   range=[-155, 240] if side_view else [-225, 260] if iso_view else [-205, 205],
                   scaleanchor="x", scaleratio=1, zeroline=True),
    )
    if side_view:
        fig.add_hline(y=0, line_dash="dot", line_color="#64748b")
    return fig
