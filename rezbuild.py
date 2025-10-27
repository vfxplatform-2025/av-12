# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def clean_build_dir(build_path):
    if os.path.exists(build_path):
        print(f"🧹 Cleaning build directory (excluding build.rxt): {build_path}")
        for item in os.listdir(build_path):
            item_path = os.path.join(build_path, item)
            if os.path.isfile(item_path) and item.endswith(".rxt"):
                print(f"🔒 Preserving {item}")
                continue
            if os.path.isdir(item_path):
                shutil.rmtree(item_path)
            elif os.path.exists(item_path):
                os.remove(item_path)

def clean_install_dir(install_path):
    if os.path.exists(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path)

def copy_package_py(source_path, install_path):
    src_pkg = os.path.join(source_path, "package.py")
    dst_pkg = os.path.join(install_path, "package.py")
    if os.path.exists(src_pkg):
        shutil.copy(src_pkg, dst_pkg)
        print(f"📄 Copied package.py → {dst_pkg}")

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "12.0.0")
    src_dir = os.path.join(source_path, "source", f"PyAV-{version}")

    clean_build_dir(build_path)
    if "install" in targets:
        clean_install_dir(install_path)

    if not os.path.exists(src_dir):
        raise RuntimeError(f"❌ Source not found: {src_dir}")

    os.makedirs(build_path, exist_ok=True)
    os.chdir(src_dir)

    python_bin = shutil.which("python3.13") or "python3.13"
    ffmpeg_root = os.environ.get("REZ_FFMPEG_ROOT")
    env = os.environ.copy()
    env["CFLAGS"] = f"-I{ffmpeg_root}/include"
    env["LDFLAGS"] = f"-L{ffmpeg_root}/lib"
    env["PKG_CONFIG_PATH"] = f"{ffmpeg_root}/lib/pkgconfig"

    run_cmd(f"{python_bin} setup.py build_ext --inplace", cwd=src_dir)

    if "install" in targets:
        run_cmd(f"{python_bin} setup.py install --prefix={install_path}", cwd=src_dir)
        copy_package_py(source_path, install_path)

    print("✅ PyAV build completed.")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        install_path="/core/Linux/APPZ/packages/av/" + os.environ["REZ_BUILD_PROJECT_VERSION"],
        targets=sys.argv[1:]
    )

