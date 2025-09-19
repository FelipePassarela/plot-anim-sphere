import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation
from mpl_toolkits.mplot3d import Axes3D


def main():
    theta = np.linspace(0, 2 * np.pi, 100)
    phi = np.linspace(0, np.pi, 100)
    theta, phi = np.meshgrid(theta, phi)

    x = np.cos(theta) * np.sin(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(phi)

    point_theta = 0.0
    point_phi = 0.0
    point_x = np.sin(point_phi) * np.cos(point_theta)
    point_y = np.sin(point_phi) * np.sin(point_theta)
    point_z = np.cos(point_phi)
    point_trajectory = []

    fig = plt.figure(figsize=(8, 8))
    ax: Axes3D = fig.add_subplot(111, projection="3d")
    # ax.plot_surface(x, y, z, color="cyan", alpha=0.6)
    scat = ax.scatter(
        point_x,
        point_y,
        point_z,
        color="red",
        s=100,
    )
    line = ax.plot(
        [0, 0],
        [0, 0],
        [0, 0],
        color="tab:red",
        linewidth=2,
    )[0]
    vector = ax.quiver(
        0,
        0,
        0,
        point_x,
        point_y,
        point_z,
    )
    ax.set_box_aspect([1, 1, 1])
    ax.set_xlim([-1, 1])
    ax.set_ylim([-1, 1])
    ax.set_zlim([-1, 1])
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    frames = np.arange(0, 360, 2)

    def update(num):
        nonlocal point_theta, point_phi, vector

        angular_speed = 10
        point_theta += angular_speed * (2 * np.pi / len(frames))
        point_theta %= 2 * np.pi
        point_phi += np.pi / len(frames)
        point_phi %= np.pi

        point_x = np.sin(point_phi) * np.cos(point_theta)
        point_y = np.sin(point_phi) * np.sin(point_theta)
        point_z = np.cos(point_phi)

        scat._offsets3d = (
            np.array([point_x]),
            np.array([point_y]),
            np.array([point_z]),
        )

        point_trajectory.append((point_x, point_y, point_z))
        traj_x, traj_y, traj_z = zip(*point_trajectory)
        line.set_data(traj_x, traj_y)
        line.set_3d_properties(traj_z)

        shrink_factor = 0.9
        vector.remove()
        vector = ax.quiver(
            0,
            0,
            point_z,
            point_x * shrink_factor,
            point_y * shrink_factor,
            0,
            color="orange",
            arrow_length_ratio=0.2,
            # linewidth=3,
        )

        theta_deg = np.degrees(point_theta)
        phi_deg = np.degrees(point_phi)
        ax.set_title(f"Theta: {theta_deg:.1f}°, Phi: {phi_deg:.1f}°")

        return (fig,)

    ani = animation.FuncAnimation(fig, update, frames=frames, interval=50)
    ani.save("sphere_animation.gif", writer="pillow")
    # plt.show()


if __name__ == "__main__":
    main()
