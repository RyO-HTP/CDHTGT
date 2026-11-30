Import("env")
import os
import shutil


def sync_firmware_files(env_obj):
    project_dir = env_obj.subst("$PROJECT_DIR")
    build_dir = env_obj.subst("$BUILD_DIR")
    progname = env_obj.subst("$PROGNAME")

    out_dirs = [
        os.path.join(project_dir, ".pio"),
        os.path.join(project_dir, ".pio", "build", "uno"),
    ]

    for ext in (".hex", ".elf"):
        src_file = os.path.join(build_dir, progname + ext)
        if os.path.isfile(src_file):
            for out_dir in out_dirs:
                os.makedirs(out_dir, exist_ok=True)
                shutil.copy2(src_file, os.path.join(out_dir, "firmware" + ext))


def post_build_copy(source, target, env):
    sync_firmware_files(env)


env.AddPostAction("$BUILD_DIR/${PROGNAME}.hex", post_build_copy)
sync_firmware_files(env)
