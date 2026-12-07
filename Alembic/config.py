{

	"downloads" : [

		"https://github.com/alembic/alembic/archive/refs/tags/1.8.3.tar.gz"

	],

	"url" : "http://www.alembic.io",

	"license" : "LICENSE.txt",

	"dependencies" : [ "Python", "OpenEXR", "Boost", "HDF5" ],

	"commands" : [

		"cmake"
			" -D CMAKE_INSTALL_PREFIX={buildDir}"
			" -D CMAKE_PREFIX_PATH={buildDir}"
			" -D Boost_NO_SYSTEM_PATHS=TRUE"
			" -D Boost_NO_BOOST_CMAKE=TRUE"
			" -D BOOST_ROOT={buildDir}"
			" -D ILMBASE_ROOT={buildDir}"
			" -D HDF5_ROOT={buildDir}"
			" -D ALEMBIC_PYILMBASE_INCLUDE_DIRECTORY={buildDir}/include/OpenEXR"
			" -D USE_HDF5=TRUE"
			" -D USE_TESTS=FALSE"
			" -D USE_ARNOLD=FALSE"
			" -D USE_PRMAN=FALSE"
			" -D USE_MAYA=FALSE"
			" ."
		,

		"cmake --build . --target install --parallel {jobs} --verbose",

	],

	"manifest" : [

		"bin/abcconvert",
		"bin/abcecho",
		"bin/abcechobounds",
		"bin/abcls",
		"bin/abcstitcher",
		"bin/abctree",

		"include/Alembic",

		"lib/libAlembic*",

		"python/alembic*",

	],

}
