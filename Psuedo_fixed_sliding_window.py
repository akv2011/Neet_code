def fixed_sliding_window(input , window_size):
    ans=window = input[0:window_size]
    for right in range (window_size, len(input)):
        left= right - window_size
        remove input[left] from window
        add input[right] to window
        ans = optimal(ans,window)
    return ans
    