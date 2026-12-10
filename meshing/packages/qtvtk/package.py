# -*- coding: utf-8 -*-
##############################################################################
# Project QtVTK
#
# CEA/DAM/DSSI, 2020
##############################################################################

from spack import *


class Qtvtk(CMakePackage):
    """Bibliotheque d'utilitaires Qt/VTK"""

    homepage = "https://github.com/LIHPC-Computational-Geometry/qtvtk"
    url = "https://github.com/LIHPC-Computational-Geometry/qtvtk/archive/refs/tags/0.0.0.tar.gz"
    git = "https://github.com/LIHPC-Computational-Geometry/qtvtk.git"
    maintainers = ["meshing_team"]

    depends_on("guitoolkitsvariables", type=("build"))
    depends_on("qtutil@5: +shared", type=("build", "link"), when="+shared")
    depends_on("qtutil@5: ~shared", type=("build", "link"), when="~shared")
    depends_on("vtkcontrib@4: +shared", type=("build", "link"), when="+shared")
    depends_on("vtkcontrib@4: ~shared", type=("build", "link"), when="~shared")
    depends_on("preferences", type=("build", "link"))
    depends_on("qt")
    depends_on("vtk-maillage +qt", type=("build", "link"))

    variant("shared", default=True, description="Creation de bibliotheques dynamiques")

    version("8.14.0", sha256="17979517d2452166007f858e1b1ec1a3117c522c5f0fa69ed522712be418a31d")
    version("8.13.0", sha256="854c84a176a6de4762ec1777628cd56931e8875ac0d2bf6a1a986d7b11d6314b")
    version("8.12.1", sha256="4fdd8953ef126a5b3fefd3470e8746f52a6f3f957124c3a5ae31d8c0c1115670")
    version("8.12.0", sha256="7cc2389f2de34bc1557448b5f2e9cdf08991dd794f131c567ad3153e90afb81b")
    version("8.11.1", sha256="48a090298dc1e8e9cfe2492b2b2f080f588d29b4c6334ecee6a4e854152f19da")
    version("8.11.0", sha256="05ae61e6c36faba0060e381cae19ad575ebabe48d309b0f417f659bf26419681")
    version("8.10.0", sha256="6c9094d7a903b5a859f1ed197976512153ec983ecc338f7f04890c44546100b5")
    version("8.9.1", sha256="e9b8c107786b2d392b1abb64ef94f1827109bbb36a6c11265956e55eea8a6e27")
    version("8.9.0", sha256="4f988ea4cb8e990262d5319ee6544eb904980c852d2ec50108c152534f1944a3")
    version("8.8.4", sha256="436fc9ea484f308e529f8ba7c60e963c48e315dc6d22fabf6bccb34ea13d4568")
    version("8.8.3", sha256="c1408a43b7d2832de99d2e3fa170ef7c7ed2a94e978b05eda5327b7ca0a7a500")
    version("8.8.2", sha256="be755be155304572c7c2eae81a67c5ecbcd3dcd3aa6372d7f4afeb7ffaad6356")
    version("8.8.1", sha256="bdbc864a487a1aede2a538e94db4182b787412bcdc75ef9f3fd602a35e7e58fa")
    version("8.8.0", sha256="fd80c02a12628aba7a214dd23589028f2d8a1e4088a9140c661ee0d63b63dee7")
    version("8.7.0", sha256="929bef89cf5a04c9214500667f741eba66c5885a2aeaedd7d05fc0f935146ad1")
    version("8.6.0", sha256="95968e9fb03e6fe229efbbc70056a4e3184d4bb6879abdbeb7e84fc17695d869")
    version("8.5.1", sha256="6a9ee744bde29ecdd157c23aff6036e614b03907dc05a6a3098fa1465e7360bc")
    version("8.5.0", sha256="134ecd42a13e2409f3cbc9a634ec8d1ab0ed763cdb9c6c05a4ca72586af8b0b7")
    version("8.4.1", sha256="8b5b0f74a27fd0664b4c94229d8488fb62fa34b2fd7a7367085215a2f850f786")
    version("8.4.0", sha256="851bcf977d03f514dec6e1c220f3585e80ad043c4b11ef45805a5916b1c16d64")
    version("7.14.8", sha256="2d9cb54c14afc38e849a25fe8fe534481402f64352c690454671e0e61a9fe0c4")
    # versions below are deprecated as sources are in the infinite void of space
    version("7.14.0",
            sha256="ff72228ae9762551e8c7be0def0a5e3289cb8c29427870beb34a375e02fec396",
            deprecated=True)
    version("7.13.1",
            sha256="09c7d5b25ea6254650e994a0bfe97f96a3cd0c7e90df74f536d8b2e5b2f9e5d8",
            deprecated=True)
    version("7.13.0",
            sha256="413b9776a81c51a9b3912d9de95ab04b4e3324a3e371f4759e690948bc9b8227",
            deprecated=True)
    version("7.1.0",
            sha256="d70a3511cac971c0f18cbb322d32e1ef7dfae41816d1c189a7167289e89091d3",
            deprecated=True)
    version("7.0.1",
            sha256="c5342f195c9f79fed62c572f405fdf67d009b89ce12e80e6fad80674dab92c06",
            deprecated=True)
    version("7.0.0",
            sha256="75abca1906b3c6a535515a29be8fddbe1e1ff39c1bb609fe423d5bd309b8d61b",
            deprecated=True)

    depends_on("cxx", type="build")  # generated

    def cmake_args(self):
        # Since version 5.4.0 VtkContrib uses common_vtk.cmake of GUIToolkitsVariables which
        # sets VTK 7, VTK 8 or VTK 9 to ON.
        args = []
        # Sous spack on est en mode "production", ce qui conditionne le repertoire ou est l'aide :
        args.append("-DPRODUCTION=ON")
        args.append(self.define_from_variant("BUILD_SHARED_LIBS", "shared"))

        return args
