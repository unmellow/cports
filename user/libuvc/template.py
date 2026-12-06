pkgname = "libuvc"
pkgver = "0.0.9"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_EXAMPLE=OFF",
    "-DBUILD_TEST=OFF",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "libjpeg-turbo-devel",
    "libusb-devel",
]
pkgdesc = "Cross-platform library for USB video devices"
license = "BSD-3-Clause"
url = "https://github.com/libuvc/libuvc"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "825775b21b8558ac2afcbc2561ab1e5081898c9b0296673fcaa7cabb6e94078e"
# Upstream CMake tests require googletest which isn't a Chimera dep
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")


@subpackage("libuvc-devel")
def _(self):
    return self.default_devel()
