{

	"downloads" : [

		"https://github.com/AcademySoftwareFoundation/openexr/archive/refs/tags/v3.4.16.tar.gz"

	],

	"url" : "http://www.openexr.com",

	"license" : "LICENSE.md",

	"dependencies" : [ "Python", "Boost", "Imath" ],

	"environment" : {

		"PATH" : "{buildDir}/bin:$PATH",
		"LD_LIBRARY_PATH" : "{buildDir}/lib",

	},

	"commands" : [

		"cmake"
			" -D CMAKE_INSTALL_PREFIX={buildDir}"
			# OpenEXR's CMake setup uses GNUInstallDirs, which unhelpfully
			# puts the libraries in `lib64`. Coax them back.
			" -D CMAKE_INSTALL_LIBDIR={buildDir}/lib"
			" -D CMAKE_PREFIX_PATH={buildDir}"
			" ."
		,

		"cmake --build . --target install --parallel {jobs} --verbose",

	],

	"manifest" : [

		"bin/exrheader",
		"include/OpenEXR",
		"lib/libIex*{sharedLibraryExtension}*",
		"lib/libIlmThread*{sharedLibraryExtension}*",
		"lib/libOpenEXR*{sharedLibraryExtension}*",

	],

}
