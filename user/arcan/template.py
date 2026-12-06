pkgname = "arcan"
pkgver = "0.7.0.1"
pkgrel = 1
build_style = "cmake"
configure_args = [
    "-DCMAKE_POLICY_VERSION_MINIMUM=3.5",
    "-DAPPL_DEST=share/arcan/appl",
    "-DDISTR_TAG=chimera",
]
cmake_dir = "src"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
    "wayland-progs",
]
makedepends = [
    "chimerautils-devel",
    "espeak-ng-devel",
    "ffmpeg-devel",
    "file-devel",
    "freetype-devel",
    "hunspell-devel",
    "libdrm-devel",
    "libuvc-devel",
    "libvncserver-devel",
    "libxkbcommon-devel",
    "luajit-devel",
    "mesa-devel",
    "mesa-gbm-devel",
    "mupdf-devel",
    "musl-bsd-headers",
    "openal-soft-devel",
    "sqlite-devel",
    "tesseract-devel",
    "udev-devel",
    "vlc-devel",
    "wayland-devel",
    "wayland-protocols",
    "xcb-util-devel",
    "xcb-util-wm-devel",
    "xz-devel",
]
pkgdesc = "Display server, multimedia framework, and desktop engine"
license = "GPL-2.0-or-later AND BSD-3-Clause AND LGPL-2.1-only AND MIT"
url = "https://arcan-fe.com"
source = f"https://codeberg.org/letoram/arcan/archive/{pkgver}.tar.gz"
sha256 = "59bd7fe4df64eb03d77f25b898402521a7eb8a11456ece81e9709a541fb94ef2"
tool_flags = {
    "CFLAGS": ["-Wno-incompatible-pointer-types"],
    "LDFLAGS": ["-lfts"],
}


@subpackage("arcan-devel")
def _(self):
    return self.default_devel()


@subpackage("arcan-encode")
def _(self):
    self.subdesc = "media encode frameserver"
    self.depends = [self.parent]
    return ["usr/bin/afsrv_encode"]


@subpackage("arcan-decode")
def _(self):
    self.subdesc = "media decode frameserver"
    self.depends = [self.parent]
    return ["usr/bin/afsrv_decode"]


def post_install(self):
    self.install_license("COPYING")
    self.install_license("data/distr/LICENSE.BSD")
    self.install_license("data/distr/LICENSE.GPL")
    self.install_license("data/distr/LICENSE.LGPL")
    self.install_license("data/distr/LICENSE.MIT")
