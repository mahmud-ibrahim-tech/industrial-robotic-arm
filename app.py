
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import time

from datetime import datetime
from zoneinfo import ZoneInfo
from main import RoboticArm
from automation import PickAndPlace
from visualization import draw_robot_2d

st.set_page_config(
    page_title="Industrial Robotic Arm",
    page_icon="🤖",
    layout="wide"
)

# Shared Mahmud Ibrahim identity; the simulation stays independent.
from pathlib import Path
st.sidebar.image(str(Path(__file__).with_name("mi-lab-logo.webp")), width=100)
st.sidebar.caption("Mahmud Ibrahim · Lernstation 01")
st.sidebar.markdown("[← Mahmud Ibrahim · Portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)")
with st.sidebar.expander("Weitere Stationen / Other stations"):
    st.markdown("**Robotics · aktuell / current**\n\n[Automation](https://mahmud-industrial-automation.streamlit.app/)\n\n[Monitoring](https://mahmud-smart-factory.streamlit.app/)\n\n[Traffic](https://mahmud-smart-traffic.streamlit.app/)\n\n[Cybersecurity](https://mahmud-industrial-security.streamlit.app/)")
st.sidebar.markdown("[Datenschutz und Nutzung](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html)")
st.sidebar.divider()


if "robot" not in st.session_state:
    st.session_state.robot = RoboticArm()

if "automation" not in st.session_state:
    st.session_state.automation = PickAndPlace()

if "last_tick" not in st.session_state:
    st.session_state.last_tick = time.monotonic()

if "j1" not in st.session_state:
    st.session_state.j1 = 0
    st.session_state.j2 = 45
    st.session_state.j3 = -45

manual = st.session_state.robot
auto = st.session_state.automation

def reset_manual():
    manual.reset()
    st.session_state.j1 = 0
    st.session_state.j2 = 45
    st.session_state.j3 = -45

def change_mode():
    if auto.running:
        auto.stop()

def start_auto():
    auto.start()
    st.session_state.last_tick = time.monotonic()

st.title("🤖 Industrial Robotic Arm")
st.caption("2D- und 3D-Simulation | Robotik | Vorwärtskinematik")

st.sidebar.header("Darstellung")
view = st.sidebar.radio(
    "Roboteransicht",
    ["3D – Isometrisch (WebGL-frei)", "2D – Seitenansicht", "2D – Draufsicht", "3D – Interaktiv"],
    key="robot_view",
    help="Die isometrische Standardansicht und 2D-Ansichten funktionieren ohne WebGL. Die interaktive 3D-Ansicht ist optional.",
)
st.sidebar.header("Betriebsart")

mode = st.sidebar.radio(
    "Steuerungsmodus",
    ["Handbetrieb", "Automatikbetrieb"],
    key="mode",
    on_change=change_mode
)

if mode == "Handbetrieb":

    st.sidebar.subheader("Gelenksteuerung")

    j1 = st.sidebar.slider(
        "J1 – Basis", -180, 180, key="j1"
    )

    j2 = st.sidebar.slider(
        "J2 – Schulter", 0, 90, key="j2"
    )

    j3 = st.sidebar.slider(
        "J3 – Ellenbogen", -120, 120, key="j3"
    )

    manual.set_angles(j1, j2, j3)

    st.sidebar.button(
        "Greifer öffnen",
        on_click=manual.open_gripper
    )

    st.sidebar.button(
        "Greifer schließen",
        on_click=manual.close_gripper
    )

    st.sidebar.button(
        "Grundposition",
        on_click=reset_manual
    )

else:
    st.sidebar.info(
        "Automatische Pick-and-Place-Simulation"
    )

st.sidebar.divider()
st.sidebar.caption(
    "Lernprojekt – keine reale Robotersteuerung."
)

def draw_robot(robot, automatic=False):

    positions = np.array(robot.joint_positions())
    x, y, z = robot.end_effector

    fig = go.Figure()

    colors = ["#64748b", "#f59e0b", "#f59e0b"]

    for i in range(3):
        fig.add_trace(go.Scatter3d(
            x=positions[i:i+2, 0],
            y=positions[i:i+2, 1],
            z=positions[i:i+2, 2],
            mode="lines",
            line=dict(color=colors[i], width=22),
            showlegend=False
        ))

    fig.add_trace(go.Scatter3d(
        x=positions[:, 0],
        y=positions[:, 1],
        z=positions[:, 2],
        mode="markers+text",
        marker=dict(
            size=9,
            color="#94a3b8",
            line=dict(color="#334155", width=2)
        ),
        text=["Basis", "Schulter", "Ellenbogen", "TCP"],
        textposition="top center",
        name="Gelenke"
    ))

    gap = 3 if robot.gripper_closed else 12
    angle = np.radians(robot.base_angle)

    for side in [-1, 1]:

        fx = x - side * gap * np.sin(angle)
        fy = y + side * gap * np.cos(angle)

        fig.add_trace(go.Scatter3d(
            x=[x, fx, fx],
            y=[y, fy, fy],
            z=[z, z, z-10],
            mode="lines",
            line=dict(color="#22c55e", width=8),
            showlegend=False
        ))

    if automatic:

        pick = auto.pick_position()

        model = RoboticArm()
        model.set_angles(*auto.place)

        px, py, pz = model.end_effector
        place = (px, py, pz - 10)

        for point, label, color in [
            (pick, "Abholstation", "#3b82f6"),
            (place, "Zielstation", "#22c55e")
        ]:
            sx, sy, sz = point

            fig.add_trace(go.Scatter3d(
                x=[sx-15, sx+15, sx+15, sx-15, sx-15],
                y=[sy-15, sy-15, sy+15, sy+15, sy-15],
                z=[sz-8] * 5,
                mode="lines",
                line=dict(color=color, width=6),
                name=label
            ))

        ox, oy, oz = auto.object_position

        fig.add_trace(go.Scatter3d(
            x=[ox],
            y=[oy],
            z=[oz],
            mode="markers",
            marker=dict(
                size=13,
                symbol="square",
                color="#ef4444"
            ),
            name="Werkstück"
        ))

    fig.update_layout(
        height=650,
        margin=dict(l=0, r=0, t=10, b=0),
        uirevision="robot",
        scene=dict(
            xaxis=dict(
                title="X (cm)", range=[-200, 200]
            ),
            yaxis=dict(
                title="Y (cm)", range=[-200, 200]
            ),
            zaxis=dict(
                title="Z (cm)", range=[-100, 240]
            ),
            aspectmode="cube"
        )
    )

    return fig

@st.fragment(
    run_every=0.35 if mode == "Automatikbetrieb" else None
)
def dashboard():

    automatic = mode == "Automatikbetrieb"

    if automatic:

        st.subheader("Automatische Ablaufsteuerung")

        a, b = st.columns(2)

        a.button(
            "▶ Zyklus starten",
            on_click=start_auto,
            disabled=auto.running,
            use_container_width=True
        )

        b.button(
            "⏹ Zyklus stoppen",
            on_click=auto.stop,
            disabled=not auto.running,
            use_container_width=True
        )

        now = time.monotonic()

        if auto.running and now - st.session_state.last_tick >= 0.35:
            auto.step()
            st.session_state.last_tick = now

        if auto.running:
            st.success(f"Aktuelle Phase: {auto.phase}")
        else:
            st.info("Automatik steht")

        progress = (
            auto.index * auto.frames + auto.frame
        ) / (len(auto.plan) * auto.frames)

        st.progress(min(1.0, progress))

        a, b = st.columns(2)

        a.metric("Abgeschlossene Zyklen", auto.completed)

        b.metric(
            "Werkstück",
            "Wird transportiert" if auto.holding else "Abgelegt / bereit"
        )

        robot = auto.robot

    else:
        robot = manual

    x, y, z = robot.end_effector

    a, b, c, d = st.columns(4)

    a.metric("X-Position", f"{x:.2f} cm")
    b.metric("Y-Position", f"{y:.2f} cm")
    c.metric("Z-Position", f"{z:.2f} cm")
    d.metric(
        "Greifer",
        "Geschlossen" if robot.gripper_closed else "Offen"
    )

    left, right = st.columns([3, 1])

    with left:

        st.subheader("Roboteransicht")
        if view == "3D – Interaktiv":
            st.caption("3D benötigt WebGL. Bei Darstellungsproblemen links die isometrische WebGL-freie Ansicht wählen.")
            figure = draw_robot(robot, automatic)
        else:
            projection = {"2D – Seitenansicht": "side", "2D – Draufsicht": "top", "3D – Isometrisch (WebGL-frei)": "iso"}[view]
            figure = draw_robot_2d(robot, projection, auto if automatic else None)
            if projection == "side":
                st.caption("Seitenansicht in der Ebene des Roboterarms; die Basisrotation wird in der Draufsicht sichtbar.")
            elif projection == "top":
                st.caption("Draufsicht auf die XY-Ebene; Höhen bleiben in der Z-Koordinate sichtbar.")
            else:
                st.caption("Isometrische Projektion derselben 3D-Geometrie. Zoom und Gelenksteuerung funktionieren ohne WebGL; keine freie Kamerarotation.")
        st.plotly_chart(figure, use_container_width=True)

    with right:

        st.subheader("Gelenkstatus")

        st.metric("J1 – Basis", f"{robot.base_angle:.1f}°")
        st.metric("J2 – Schulter", f"{robot.shoulder_angle:.1f}°")
        st.metric("J3 – Ellenbogen", f"{robot.elbow_angle:.1f}°")

        if robot.gripper_closed:
            st.warning("Greifer geschlossen")
        else:
            st.success("Greifer offen")

        if min(p[2] for p in robot.joint_positions()) < 0:
            st.warning("Position unterhalb der Bodenebene")

    st.divider()

    st.subheader("Gelenkkoordinaten")

    positions = np.array(robot.joint_positions())

    st.dataframe(
        pd.DataFrame({
            "Gelenk": ["Basis", "Schulter", "Ellenbogen", "TCP"],
            "X (cm)": positions[:, 0],
            "Y (cm)": positions[:, 1],
            "Z (cm)": positions[:, 2]
        }),
        hide_index=True
    )

    if automatic:

        st.subheader("Ereignisprotokoll")

        if auto.events:

            rows = []

            for event in auto.events:

                local_time = datetime.fromisoformat(
                    event["time"]
                ).astimezone(ZoneInfo("Europe/Berlin"))

                rows.append({
                    "Zeit": local_time.strftime("%H:%M:%S"),
                    "Ereignis": event["message"]
                })

            st.dataframe(
                pd.DataFrame(rows),
                hide_index=True
            )

dashboard()

st.caption(
    "Kinematische Simulation ohne vollständige "
    "Kollisionsprüfung oder reale Maschinensteuerung."
)