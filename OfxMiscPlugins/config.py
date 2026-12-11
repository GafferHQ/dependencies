{

	# Core plugins used by the GafferOFX tests. The OpenFX SDK
	# examples provide BasicGain, BoxBlur and Invert; the BoxBlur patch
	# adds the example used by the host and image-node tests.
	"downloads" : [

		"https://github.com/NatronGitHub/openfx/archive/2303ff811bee3ffe085287602f684fe5fe5357e0.tar.gz",

	],

	"url" : "https://openfx.readthedocs.io",

	"license" : None,

	# The example plugin build is only supported on Linux.
	"enabled" : False,

	"platform:linux" : {

		"enabled" : True,

		"commands" : [

			# Build only the examples used by the core tests.
			"make -C Examples/Basic -j {jobs} DEBUGNAME=release DEBUGFLAG=-O3",
			"make -C Examples/BoxBlur -j {jobs} DEBUGNAME=release DEBUGFLAG=-O3",
			"make -C Examples/Invert -j {jobs} DEBUGNAME=release DEBUGFLAG=-O3",

			# Install the .ofx.bundle directories into the build directory.
			"rm -rf {buildDir}/ofxPlugins",
			"mkdir -p {buildDir}/ofxPlugins",
			"cp -r Examples/Basic/Linux-64-release/*.ofx.bundle {buildDir}/ofxPlugins/",
			"cp -r Examples/BoxBlur/Linux-64-release/*.ofx.bundle {buildDir}/ofxPlugins/",
			"cp -r Examples/Invert/Linux-64-release/*.ofx.bundle {buildDir}/ofxPlugins/",

		],

	},

	"manifest" : [

		"ofxPlugins",

	],

}
