from quotient import screen, read
ROOT="/workspace/nucleus/work/projects/p-412f6dd3641848eaad4bbd59bf746fae/repo"
# positive control: <x,y | x^2 y^-3, (xy)^5> is A5, perfect and nontrivial.
ctrl=[("ctrl-A5",[tuple([1,1,-2,-2,-2]),tuple([1,2]*5)])]
# negative control: the trivial presentation itself
ctrl.append(("ctrl-trivial",[tuple([1]),tuple([2])]))
print("positive control must be caught:")
for n in (2,3,4):
    print(n, screen(ctrl,n,None,"ctl"))
    break
print(screen(ctrl,5,None,"ctl"))
