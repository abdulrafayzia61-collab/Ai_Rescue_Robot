"""Entry point.  python main.py --mode demo [--headless] | --sensor-test"""
import argparse
import sys
import time

from rescue_robot.config import load_config
from rescue_robot.logger import make_logger, save_results


def run(args):
    cfg = load_config(args.config)
    if args.sensor_test:
        from rescue_robot.sensor_test import run_sensor_test
        result = run_sensor_test(cfg)
        print("Saved:", save_results(result, name="sensor_test.json"))
        return 0 if result["passed"] else 2

    from rescue_robot.mission_manager import Mission
    log = make_logger()
    mission = Mission(cfg, args.mode, args.seed, gui=not args.headless, log=log)
    vis = None
    if not args.headless:
        from rescue_robot.visualization import Visualizer
        vis = Visualizer(mission, dashboard=not args.no_dashboard)
    period = 1 / cfg.sim.control_hz / cfg.sim.realtime_factor
    try:
        while not mission.fsm.finished:
            start = time.time()
            if vis:
                vis.handle_input()
                if vis.quit or not mission.sim.connected:
                    break
                if not vis.paused:
                    mission.step()
                vis.draw()
                time.sleep(max(0.0, period - (time.time() - start)))
            else:
                mission.step()
        if not mission.fsm.finished:
            mission.reason = "stopped by user"
        summary = mission.summary()
        print("Results saved:", save_results(summary))
        print(f"Success: {summary['success']} | rescued {summary['victims_rescued']}/{summary['victims_briefed']}"
              f" | sim time {summary['sim_time_s']} s | {summary['reason']}")
        if vis and not vis.quit and args.wait:
            print("Press Esc in the simulator window to close.")
            while not vis.quit and mission.sim.connected:
                vis.handle_input()
                vis.draw()
                time.sleep(0.05)
        return 0 if summary["success"] else 2
    except KeyboardInterrupt:
        print("Interrupted.")
        return 130
    finally:
        if vis:
            vis.close()
        mission.close()


def main(argv=None):
    ap = argparse.ArgumentParser(description="AI Autonomous Disaster Rescue Robot (simulation)")
    ap.add_argument("--mode", choices=["demo", "random"], default="demo")
    ap.add_argument("--seed", type=int, default=0, help="seed for --mode random")
    ap.add_argument("--headless", action="store_true", help="run without any window")
    ap.add_argument("--sensor-test", action="store_true")
    ap.add_argument("--no-dashboard", action="store_true")
    ap.add_argument("--no-wait", dest="wait", action="store_false", help="close the window when finished")
    ap.add_argument("--config", default=None)
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
