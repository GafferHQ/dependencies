{

	"downloads" : [

		"https://github.com/imageworks/pystring/archive/refs/tags/v1.2.0.tar.gz",

	],

	"url" : "https://github.com/imageworks/pystring",

	"license" : "LICENSE",

	"commands" : [

		"mkdir build",
		"cd build &&"
			" cmake"
			" -D CMAKE_INSTALL_PREFIX={buildDir}"
			" -D CMAKE_INSTALL_LIBDIR={buildDir}/lib"
			" -D BUILD_SHARED_LIBS=ON"
			" ..",
		"cd build && cmake --build . --target install --parallel {jobs}",
		"mkdir -p {buildDir}/include/pystring && cp pystring.h {buildDir}/include/pystring",

	],

	"manifest" : [

		"lib/libpystring*{sharedLibraryExtension}*",

	],

}
