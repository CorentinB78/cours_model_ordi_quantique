SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
#echo "Code is at $SCRIPT_DIR"
cd $(python -c "from distutils.sysconfig import get_python_lib; print(get_python_lib())")
echo "Installing in:"
pwd
echo "$SCRIPT_DIR" > cours_moq_tools.pth
