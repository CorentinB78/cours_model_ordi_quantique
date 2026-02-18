cd $(python -c "from distutils.sysconfig import get_python_lib; print(get_python_lib())")
echo "Uninstalling from:"
pwd
rm -v cours_moq_tools.pth
