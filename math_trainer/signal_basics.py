"""Digital signal processing foundations, from the sampling clock to local spectra."""

from .signal_types import Chapter


CHAPTERS = {
    "sampling": Chapter(
        "From voltage to digital samples",
        "A microphone picks up a quiet note and a loud click. The clock determines whether the recorder "
        "follows rapid changes. Its voltage range and number of bits determine whether it preserves the "
        "quiet detail and the top of the click. Diagnose these limits separately.",
        (
            ("What the clock fixes",
             r"An analogue anti-aliasing filter first limits the bandwidth reaching the analogue-to-digital "
             r"converter (ADC). A uniform clock "
             r"then produces $x[n]=x(nT_s)$ for integer $n$, with sampling rate $f_s=1/T_s$ in hertz. "
             r"The samples still have continuous amplitude in this model. At 2 kHz the spacing is half a "
             r"millisecond. A block of $N$ readings occupies $N/f_s$ seconds of recording time, though the "
             r"first and last timestamps differ by $(N-1)/f_s$."),
            ("What the bit depth fixes",
             r"Quantisation maps a continuum of voltages onto a finite codebook. An ideal uniform "
             r"$b$-bit converter divides $[L,U)$ into $2^b$ bins of width "
             r"$\Delta=(U-L)/2^b$. Assign each in-range reading to bin "
             r"$j=\lfloor(x-L)/\Delta\rfloor$ and represent it by the midpoint "
             r"$L+(j+1/2)\Delta$. Midpoints bound the absolute error by half a step. Each extra bit "
             r"halves the step at fixed range. A wider range accommodates larger peaks but coarsens the grid."),
            ("When an error model is credible",
             r"If the rounding error spreads uniformly across $[-\Delta/2,\Delta/2]$, symmetry gives zero "
             r"mean. Integrating $e^2/\Delta$ over that interval gives variance $\Delta^2/12$. This is a "
             r"model for sufficiently varied inputs. A constant voltage can give the same error forever. "
             r"Overload clips the code at an endpoint and removes the half-step guarantee."),
            ("Returning to a waveform",
             "A digital-to-analogue converter (DAC) can hold each level until the next clock tick. A reconstruction "
             "filter smooths the steps and suppresses unwanted spectral copies. Even perfect interpolation "
             "cannot recover which voltage within a quantisation bin originally produced a given code."),
        ),
        (
            r"A vibration recorder uses three bits over $[-2,2)$ volts. Its eight bins each span "
            r"$4/8=0.5$ V. A reading of 0.62 V is 2.62 V above the lower limit.",
            r"Dividing by 0.5 and rounding down gives code 5. Its bin is $[0.5,1)$, so the recorded "
            r"level is 0.75 V and the error is $+0.13$ V.",
            "A 2.4 V peak saturates at code 7, represented by 1.75 V. The error magnitude reaches "
            "0.65 V. Reduce the input gain if preserving this peak matters.",
        ),
        "A faster clock cannot restore a clipped peak. Look for repeated extreme codes and inspect the analogue range.",
        "You double the input range and add one bit. How does the worst in-range midpoint error change?",
        "It stays the same. Twice the range is divided into twice as many bins, preserving both the bin width and its half-step error bound.",
        ("fourier-bins", "filter-before-decimating"),
    ),
    "periodicity": Chapter(
        "Sinusoids, phase and periodicity",
        "Imagine a motor shaft with a painted dot. Watching its shadow gives a sinusoid. Watching both "
        "coordinates gives a rotating vector. The vector keeps track of which way the dot moves when two "
        "positions have the same shadow.",
        (
            ("A rotating coordinate",
             r"Write $z(t)=A e^{i(2\pi f t+\phi)}$ with amplitude $A>0$, frequency $f$ in cycles per "
             r"second and initial angle $\phi$ in radians. Euler’s identity $e^{i\theta}=\cos\theta+i\sin\theta$ "
             r"makes the horizontal coordinate a cosine. For $f\ne 0$ the vector first returns after "
             r"$1/|f|$ seconds. A delay of $\tau$ seconds subtracts $2\pi f\tau$ from the phase."),
            ("Two directions make a real tone",
             r"Adding opposite rotations cancels their vertical coordinates. Thus "
             r"$A\cos\theta=(A/2)e^{i\theta}+(A/2)e^{-i\theta}$. A real oscillation splits its amplitude "
             r"between two complex components. The phases of these components have opposite signs. This "
             r"pairing will matter when reading the height of a spectral peak."),
            ("Change the units at sampling",
             r"At sample $n$ the angle is $\Omega n+\phi$, where $\Omega=2\pi f/f_s$ radians per sample. "
             r"Adding $2\pi k$ to $\Omega$ adds an integer number of turns at every sample for any integer "
             r"$k$. A sampled complex tone therefore identifies frequency only modulo the sampling rate."),
            ("Will the samples repeat exactly?",
             r"A positive integer $P$ is a period of the complex sequence precisely when $e^{i\Omega P}=1$. "
             r"Equivalently $\Omega P=2\pi q$ for an integer $q$. Reduce $f/f_s$ to a fraction in lowest "
             r"terms. Its denominator is the smallest period. An irrational ratio gives no exact repeat. "
             r"Several periodic components repeat together after any common multiple of their periods."),
        ),
        (
            r"Sample a 375 Hz rotation at 1 kHz. Each tick advances the vector by $375/1000=3/8$ "
            r"of a turn, or $3\pi/4$ radians.",
            "The original rotation takes about 2.67 sample spacings. The sample sequence needs eight "
            "ticks to line up again, by which point the shaft has turned three times.",
            "Add a 250 Hz rotation at the same clock rate. Its period of four samples fits twice "
            "inside the eight-sample block. The combined sequence repeats after eight ticks.",
        ),
        "Rounding the number of samples in one continuous cycle can introduce a phase jump every time a block loops.",
        r"A sampled complex tone has $\Omega=-4\pi/7$. What is its period and which positive angular frequency gives identical samples?",
        r"The ratio is $-2/7$, so the vector completes two clockwise turns in seven samples. "
        r"Adding $2\pi$ gives $10\pi/7$ radians per sample, with exactly the same sampled positions.",
        ("complex-roots", "fourier-modes", "fourier-bins"),
    ),
    "lti": Chapter(
        "Impulse response and linear systems",
        "A short tap in a stairwell produces a direct sound followed by reflections. If a second tap "
        "gives the same pattern a little later and the two responses add, a single measured response "
        "can predict the sound of a whole sequence of taps.",
        (
            ("Two properties to test",
             r"A system $S$ is linear when $S(ax+by)=aS(x)+bS(y)$ for arbitrary inputs and scalars. "
             r"It is time invariant when delaying the input simply delays the output by the same amount. "
             r"Together these give an LTI system. Clipping breaks scaling. Multiplication by the sample "
             r"index is linear but breaks shift invariance. Use a fixed zero initial state when testing a filter."),
            ("Build the input from impulses",
             r"The discrete impulse $\delta[n]$ is one at zero and zero elsewhere. Every finite input has "
             r"the expansion $x[n]=\sum_k x[k]\delta[n-k]$. Let $h=S(\delta)$. A shifted impulse produces "
             r"$h[n-k]$, and linearity then gives the convolution $y[n]=\sum_k x[k]h[n-k]$. The same "
             r"formula extends to infinite sums when the system permits the limiting operation, for example "
             r"a bounded linear operator on absolutely summable sequences."),
            ("Read a convolution at one instant",
             r"Hold $n$ fixed and scan input time $k$. The lag $n-k$ decreases as $k$ increases, which "
             r"explains the reversal of the second factor. A causal convolution uses only present and "
             r"past inputs, exactly when $h[m]=0$ for every negative lag $m$. Check that property before "
             r"using a centred smoother on a live stream."),
            ("Continuous time and units",
             r"The continuous impulse is a distribution of unit area. Its defining sampling property gives "
             r"$\int x(\tau)\delta(t-\tau)\,d\tau=x(t)$ for suitable continuous signals. Superposing "
             r"shifted impulse responses gives $y(t)=\int x(\tau)h(t-\tau)\,d\tau$ over the real line. "
             r"A rectangular quadrature approximation includes the spacing between samples as an area factor."),
        ),
        (
            r"Let the stairwell response have $h[0]=1$ and $h[2]=0.4$, zero otherwise. The convolution "
            r"reduces to $y[n]=x[n]+0.4x[n-2]$.",
            r"Send taps $x[0]=5$ and $x[2]=-1$, with silence elsewhere. At sample two the first reflection "
            r"adds to the second tap, giving $-1+0.4\cdot5=1$.",
            r"At sample four only the second reflection remains. The full response from zero to four is "
            r"$(5,0,1,0,-0.4)$. A recording that stops with the input loses part of the echo.",
        ),
        "An impulse test alone cannot establish linearity. A nonlinear system might reproduce that one test exactly.",
        r"Does $y[n]=x[n]-x[n+1]$ define a causal LTI system?",
        r"It is linear and commutes with shifts, but it needs a future reading. Its impulse response "
        r"$\delta[n]-\delta[n+1]$ has a nonzero value at lag $-1$.",
        ("linear-maps", "frequency-filtering", "convolution-or-correlation"),
    ),
    "fourier-series": Chapter(
        "Fourier series and harmonics",
        "A motor delivers a brief push once per revolution. The push repeats at the shaft frequency, "
        "yet its sharp edges also excite higher frequencies. A Fourier series measures how much of each "
        "harmonic contributes to the repeating waveform.",
        (
            ("Choose one period",
             r"Let $x(t)$ repeat every $T$ seconds and have finite energy over one period. The building "
             r"blocks $u_k(t)=e^{i2\pi kt/T}$ complete integer numbers of turns in that interval. Integers "
             r"$k$ can be positive, negative or zero. The zero harmonic is constant and will capture the "
             r"average level. A valid period can be longer than the shortest one."),
            ("Extract a coefficient",
             r"Average $u_j(t)\overline{u_k(t)}$ over a period. If $j=k$ the product is one. Otherwise "
             r"it makes a nonzero integer number of turns and averages to zero. This orthogonality leaves "
             r"only the matching component when we project the waveform onto harmonic $k$, giving "
             r"$c_k=\frac{1}{T}\int_0^T x(t)e^{-i2\pi kt/T}\,dt$. The result is independent of where "
             r"the integration interval of length $T$ starts."),
            ("Reconstruct and check the power",
             r"Summing $c_k u_k(t)$ for $-K\le k\le K$ gives the least mean-square error among combinations "
             r"of those harmonics. Orthogonality eliminates cross terms in the error. Completeness gives "
             r"mean-square convergence as $K$ grows and Parseval’s identity "
             r"$\frac{1}{T}\int_0^T |x(t)|^2\,dt=\sum_k |c_k|^2$. Real signals satisfy "
             r"$c_{-k}=\overline{c_k}$, so a nonzero positive harmonic and its partner contribute twice "
             r"the squared magnitude of one coefficient."),
            ("Interpret sharp edges",
             "For a piecewise smooth periodic waveform, symmetric Fourier sums converge at a jump to "
             "the midpoint of the two limits. Adding harmonics narrows the region of ringing near a "
             "step, but its peak overshoot persists. This is the Gibbs phenomenon."),
        ),
        (
            "A valve is open for the middle half of each cycle. Put time zero at the centre of an open "
            r"interval. Its indicator equals one for $|t|<T/4$ within the centred period. The mean is $c_0=1/2$.",
            r"For $k\ne 0$, integrate the exponential only over the open interval. The two endpoint "
            r"terms simplify to $c_k=\sin(\pi k/2)/(\pi k)$. Every nonzero even harmonic vanishes.",
            r"The first harmonic pair gives $(2/\pi)\cos(2\pi t/T)$. Its power is $2/\pi^2$. Together "
            r"with the constant component it accounts for about 0.453 of the total mean square 0.5.",
        ),
        r"For a real signal the positive and negative harmonics pair up. The cosine amplitude is $2|c_k|$ for $k>0$. The coefficient itself can be complex.",
        "If the valve opens a quarter cycle later, what happens to the first positive coefficient and the total power?",
        r"Substituting the delayed time into the series multiplies $c_k$ by $e^{-i2\pi k/4}$. The first "
        r"coefficient becomes $-i/\pi$. Every magnitude and hence the total power stays fixed.",
        ("orthogonality", "fourier-modes", "fft-scaling"),
    ),
    "fourier-transform": Chapter(
        "Continuous and discrete-time Fourier transforms",
        "A single tap has no natural repeat period. To learn which frequencies it can excite, correlate it "
        "with rotations at every frequency. A continuous-time waveform and a sequence of samples both "
        "admit this test, but their frequency axes behave differently.",
        (
            ("From a harmonic grid to a continuum",
             r"Repeat a finite pulse every $T$ seconds without overlap. Its Fourier series coefficient at "
             r"$f=k/T$ is $X(f)/T$, where $X(f)=\int_{-\infty}^{\infty}x(t)e^{-i2\pi ft}\,dt$. This "
             r"continuous Fourier transform uses hertz. As $T$ grows, frequency spacing $1/T$ shrinks. "
             r"The synthesis sum suggests the inverse integral $x(t)=\int_{-\infty}^{\infty}X(f)e^{i2\pi ft}\,df$. "
             r"For instance, inversion holds at continuity points when both signal and transform are absolutely integrable."),
            ("Replace time by an integer index",
             r"For an absolutely summable sequence the discrete-time Fourier transform (DTFT) is "
             r"$X_d(\Omega)=\sum_{n=-\infty}^{\infty}x[n]e^{-i\Omega n}$. The argument is continuous "
             r"in radians per sample. Since $e^{-i2\pi n}=1$ for every integer $n$, the spectrum repeats "
             r"after $2\pi$. One full period contains all the information."),
            ("Explain the inverse scaling",
             r"Multiply by $e^{i\Omega m}$ and integrate from $-\pi$ to $\pi$. All terms with $n\ne m$ "
             r"integrate to zero and the remaining exponential is one. Thus "
             r"$x[m]=\frac{1}{2\pi}\int_{-\pi}^{\pi}X_d(\Omega)e^{i\Omega m}\,d\Omega$. "
             r"Absolute summability justifies exchanging the sum and integral."),
            ("Predict the effect of delay",
             r"Shifting the time variable inside the transform gives a phase factor $e^{-i2\pi f\tau}$ "
             r"for a continuous delay of $\tau$ seconds, or $e^{-i\Omega m}$ for a discrete delay of "
             r"$m$ samples. Both have unit magnitude. A magnitude-only measurement cannot tell when a pulse arrived."),
        ),
        (
            r"Take a decaying pulse $x(t)=e^{-at}$ for $t\ge0$, zero earlier, with $a>0$. Combining "
            r"the decay and rotation gives the integral of $e^{-(a+i2\pi f)t}$ from zero to infinity.",
            r"The upper endpoint vanishes, giving $X(f)=1/(a+i2\pi f)$. At $a=2$ per second its "
            r"zero-frequency value is 0.5 seconds, equal to the area for unit amplitude.",
            r"Sample every $T_s=(\ln 2)/2$ seconds. The sequence is $(1,1/2,1/4,\ldots)$. Its geometric "
            r"sum gives $X_d(\Omega)=1/(1-e^{-i\Omega}/2)$, with values 2 at zero and $2/3$ at $\pi$.",
        ),
        "A sampled waveform still has a continuous DTFT frequency variable. A finite list of bins requires another step.",
        r"Which finite sequence has DTFT $3+2\cos(2\Omega)$?",
        r"Expand the cosine into two rotations. The constant gives $x[0]=3$ and the remaining terms give "
        r"$x[-2]=x[2]=1$. Every other sample vanishes.",
        ("integral", "complex-roots", "fourier-bins"),
    ),
    "reconstruction": Chapter(
        "Sampling theorem and reconstruction",
        "A sensor can record a waveform perfectly at every clock tick and still leave its motion between "
        "ticks ambiguous. The sampling theorem rules out those alternatives by limiting the frequencies "
        "the waveform may contain.",
        (
            ("Model an ideal sampler",
             r"Let $T_s=1/f_s$. Represent the measurements as weighted impulses "
             r"$x_s(t)=\sum_n x(nT_s)\delta(t-nT_s)$. This equals the original waveform multiplied by "
             r"a periodic impulse train in the distributional sense. Each impulse carries the sample as "
             r"its area. The train has one unit impulse per period, so every Fourier series coefficient is $1/T_s$."),
            ("See the spectral copies",
             r"Multiplication by the train adds shifted copies of the original spectrum. Each harmonic "
             r"moves $X(f)$ by an integer multiple of $f_s$, giving "
             r"$X_s(f)=f_s\sum_k X(f-kf_s)$. If $X$ vanishes outside $[-B,B]$ and $f_s>2B$, adjacent "
             r"copies have a gap. Overlap mixes contributions at the same frequency. This is aliasing."),
            ("Recover the baseband",
             r"For a finite-energy bandlimited signal with ideal samples over all integer times, pass "
             r"$|f|<f_s/2$ with gain $T_s$ and reject the other copies. Integrating this rectangular "
             r"frequency response gives $\mathrm{sinc}(t/T_s)$, where "
             r"$\mathrm{sinc}(u)=\sin(\pi u)/(\pi u)$ with value one at zero. Filtering the impulses gives "
             r"$x(t)=\sum_n x[n]\mathrm{sinc}(t/T_s-n)$. Each shifted kernel vanishes at every other tick."),
            ("Reduce the rate safely",
             r"Decimation by an integer $M>1$ keeps every $M$th sample. Before discarding samples, suppress "
             r"frequencies at and above the new Nyquist frequency $f_s/(2M)$, equivalent to $\pi/M$ "
             r"radians per original sample. A practical low-pass filter needs a transition band, so keep "
             r"the desired frequencies comfortably below this limit."),
        ),
        (
            "An accelerometer samples at 12 kHz. A data logger wants to keep every fourth reading, "
            "preserving motion up to 1.1 kHz. The new clock runs at 3 kHz and the new Nyquist frequency is 1.5 kHz.",
            "A 2.2 kHz motor vibration would then fold to 0.8 kHz. Subtract one new sampling rate to "
            "obtain −0.8 kHz and take the absolute value for the apparent frequency of a real cosine.",
            "Pass the desired signal through 1.1 kHz and attenuate the stopband from 1.5 kHz onwards "
            "before the rate change. The filter has 400 Hz for its transition.",
        ),
        "A sinusoid exactly at half the sampling rate can disappear if every sample lands on a zero crossing.",
        r"An ideal sampler records $x[n]=\delta[n]$. Under ideal baseband interpolation to $f_s/2$, "
        r"what is the reconstructed value halfway to the next tick?",
        r"Only the kernel centred at zero contributes. Its value is $\mathrm{sinc}(1/2)=2/\pi$, "
        r"which differs from the straight-line estimate of one half.",
        ("filter-before-decimating", "fourier-bins"),
    ),
    "dft": Chapter(
        "DFT bins, amplitude and spectral leakage",
        "A recorder supplies a finite block of samples. The discrete Fourier transform compares that "
        "block with patterns that loop exactly across its boundaries. A tone that completes a whole "
        "number of cycles fits a pattern precisely. Otherwise its contribution spreads across bins.",
        (
            ("Analyse and synthesise a block",
             r"For $N$ samples indexed from zero, use the unscaled forward transform "
             r"$X[k]=\sum_{n=0}^{N-1}x[n]e^{-i2\pi kn/N}$ for $0\le k<N$. These are equally spaced samples "
             r"of the DTFT of the zero-extended block. Inversion gives "
             r"$x[n]=\frac{1}{N}\sum_{k=0}^{N-1}X[k]e^{i2\pi kn/N}$. The factor $1/N$ cancels the squared "
             r"length of each orthogonal basis vector. Consequently $\sum_n|x[n]|^2=\sum_k|X[k]|^2/N$."),
            ("Read positive and negative frequencies",
             r"Bin spacing is $f_s/N$ hertz. Above $N/2$, use $(k-N)f_s/N$ to read a negative frequency. "
             r"Real data satisfy $X[N-k]=\overline{X[k]}$ for $0<k<N$. For an isolated bin-centred cosine "
             r"with a rectangular window and $0<k<N/2$, its amplitude is $2|X[k]|/N$ and the angle of "
             r"$X[k]$ gives its initial phase. DC and the even-length Nyquist bin are their own partners."),
            ("Understand the fast algorithm",
             r"A fast Fourier transform (FFT) computes the same DFT efficiently. For even $N$, split the sum into even and odd "
             r"samples. Their half-length transforms $E[k]$ and $O[k]$ combine as "
             r"$X[k]=E[k]+e^{-i2\pi k/N}O[k]$. The bin half a block away uses the same two terms with "
             r"subtraction. Repeating this split for powers of two takes $O(N\log N)$ operations."),
            ("Diagnose leakage",
             "An off-grid tone leaves a residual rotation when compared with a nearby bin. Its phasors "
             "generally fail to cancel in the other bins. A taper such as a Hann window reduces distant "
             "sidelobes while broadening the main lobe. Zero padding samples the same spectral curve more "
             "densely. Resolving nearby tones usually calls for a longer observation."),
        ),
        (
            r"Take $N=12$ samples at 600 Hz of $x[n]=1+3\sin(2\pi n/3)$. The spacing is 50 Hz, "
            r"so the 200 Hz oscillation falls at bin 4 and its opposite at bin 8.",
            r"Using $\sin\theta=(e^{i\theta}-e^{-i\theta})/(2i)$ gives $X[4]=-18i$ and $X[8]=18i$. "
            r"The offset gives $X[0]=12$. Orthogonality sets all other bins to zero.",
            r"The energy is $(12^2+2\cdot18^2)/12=66$. Dividing again by 12 yields mean square 5.5, "
            r"the constant contribution 1 plus the sinusoidal contribution $3^2/2$.",
        ),
        "Doubling every bin in a one-sided amplitude plot overstates DC and, for even lengths, the Nyquist component.",
        r"With eight samples of $x[n]=2(-1)^n$, which bin carries the energy and what is its coefficient?",
        r"The signs alternate at $\pi$ radians per sample. Bin 4 matches that rotation, making all "
        r"eight products equal to two. The coefficient is 16 and its magnitude divided by eight already gives amplitude two.",
        ("fourier-bins", "fft-scaling", "fourier-modes"),
    ),
    "convolution": Chapter(
        "The convolution theorem and fast filtering",
        "An echo filter can add hundreds of delayed copies of a signal. Working in frequency lets each "
        "sinusoid receive one complex gain instead. The challenge is to keep an echo at the end of one "
        "block from reappearing at the beginning of that same block.",
        (
            ("Turn shifts into products",
             r"For absolutely summable sequences, substitute $y[n]=\sum_m h[m]x[n-m]$ into the DTFT. "
             r"Exchange the two sums and set $r=n-m$. The rotation separates into "
             r"$e^{-i\Omega m}e^{-i\Omega r}$, leaving independent sums over $m$ and $r$. Hence "
             r"$Y(\Omega)=H(\Omega)X(\Omega)$. The same substitution in the integrals proves the continuous "
             r"convolution theorem for absolutely integrable waveforms with frequency measured in hertz."),
            ("Why block multiplication wraps",
             r"Multiply two unscaled $N$-point DFTs bin by bin and invert. For each pair of input indices "
             r"$j,m$, the inverse sum averages a rotation with exponent $i2\pi k(n-j-m)/N$. It survives "
             r"exactly when $j+m$ equals $n$ modulo $N$. The result is circular convolution "
             r"$y_c[n]=\sum_{m=0}^{N-1}h[m]x[(n-m)\bmod N]$. This is appropriate for signals on a ring."),
            ("Recover the linear result",
             r"For input lengths $L$ and $M$ starting at zero, the largest index sum is $L+M-2$. "
             r"Pad both inputs to a common length $N\ge L+M-1$. No contributing pair then wraps, and "
             r"the first $L+M-1$ inverse samples are the full linear convolution. Extra positions are zero "
             r"apart from numerical error."),
            ("Process a continuous stream",
             r"In overlap-add filtering, partition the input into successive blocks of $L$ samples. "
             r"Transform the padded $M$-tap filter once and reuse it for every padded block. Shift each "
             r"filtered result back to its start time and add the overlapping tails. This works by "
             r"linearity. Larger blocks can improve throughput at the price of waiting longer for samples."),
        ),
        (
            r"Filter $x=(2,1,-1)$ with $h=(1,2)$. Direct convolution adds the input to twice its "
            r"one-sample delay, giving $(2,5,1,-2)$. Four positions are required.",
            r"A three-point circular calculation instead returns $(0,5,1)$. The final contribution "
            r"$-2$ has folded into the first sample.",
            r"With four-point transforms, the zero-frequency product is $(2+1-1)(1+2)=6$. Check the "
            r"output sum $2+5+1-2=6$. This verifies the total, but even the wrapped output passes that "
            r"check. Verify the endpoints too.",
        ),
        "Cropping a wrapped result cannot remove contributions that have already landed on valid output samples.",
        "A 17-tap filter uses a 64-point FFT. How many fresh samples can one overlap-add block contain at most?",
        r"The output needs $L+16$ positions. Taking $L=48$ fills the transform exactly. The final "
        r"16 positions of the result overlap the start of the next filtered block.",
        ("frequency-filtering", "fourier-modes"),
    ),
    "filters": Chapter(
        "FIR and IIR filters",
        "A noisy thermometer can be smoothed by averaging recent readings or by blending the latest "
        "reading with a running estimate. Both reduce rapid fluctuations. Only the second keeps a "
        "fading memory of arbitrarily old readings when the blending weights stay strictly between zero and one.",
        (
            ("Describe the update",
             r"A causal linear filter at rest can be specified by a constant-coefficient difference equation "
             r"$y[n]=\sum_{k=0}^{M}b_k x[n-k]-\sum_{j=1}^{P}a_j y[n-j]$. With no feedback the impulse "
             r"response consists of the coefficients $b_k$. This is a finite impulse response (FIR) filter. "
             r"Feedback can produce an infinite impulse response (IIR), though exact cancellation can leave "
             r"a recursive implementation with a finite response."),
            ("Measure sinusoidal gain",
             r"Apply $x[n]=e^{i\Omega n}$ to a stable convolution. Pulling this common factor out of the "
             r"sum gives $y[n]=H(e^{i\Omega})e^{i\Omega n}$, where $H(e^{i\Omega})=\sum_k h[k]e^{-i\Omega k}$. "
             r"The magnitude controls amplitude and the argument adds phase wherever the gain is nonzero. "
             r"Inspect $\Omega=0$ for constant inputs and $\Omega=\pi$ for alternating inputs. A filter "
             r"started at a finite time can also show a transient."),
            ("Select a passband",
             r"Compare $|H|$ across frequencies. A low-pass smoother preserves slow changes while attenuating fast ones. "
             r"A high-pass first difference $x[n]-x[n-1]$ removes a constant and doubles the amplitude at "
             r"$\Omega=\pi$. A band-pass filter isolates a range between two cutoffs. A band-stop filter rejects "
             r"that range, for example a narrow band around a mains hum."),
            ("Locate poles and zeros",
             r"The transform $H(z)=\sum_n h[n]z^{-n}$ sums the response wherever the series converges. "
             r"Transforming the recurrence with zero initial conditions gives "
             r"$H(z)=(\sum_k b_k z^{-k})/(1+\sum_j a_j z^{-j})$. After clearing negative powers "
             r"and cancelling common factors, denominator "
             r"roots are poles and numerator roots are zeros. A zero on the unit circle suppresses the "
             r"corresponding frequency in a stable filter."),
            ("Check bounded inputs",
             r"If $|x[n]|\le C$, then $|y[n]|\le C\sum_k|h[k]|$. Absolute summability is the criterion "
             r"for bounded-input bounded-output stability. For a causal rational transfer function this "
             r"requires every pole strictly inside the unit circle. Then the transform converges on that "
             r"circle and evaluation at $z=e^{i\Omega}$ gives the frequency response."),
        ),
        (
            r"Use $y[n]=0.25x[n]+0.75y[n-1]$, starting from zero. A unit impulse produces "
            r"$h[n]=0.25(0.75)^n$ for $n\ge0$. The pole at 0.75 gives a decaying tail.",
            r"The geometric sum yields $H(z)=0.25/(1-0.75z^{-1})$. At $z=1$ the gain is one. "
            r"At $z=-1$ the gain is $1/7$. A constant signal survives while rapid alternation shrinks.",
            r"For a unit step beginning at zero, sum the first $n+1$ impulse samples. The output "
            r"$1-0.75^{n+1}$ approaches one from below. This explains the delay in following a sudden rise.",
        ),
        "A denominator that is nonzero on the unit circle alone does not guarantee causal stability. A pole outside it can produce a growing response.",
        r"Which frequencies does the FIR difference $y[n]=x[n]-x[n-1]$ suppress and emphasise?",
        r"Its response $1-e^{-i\Omega}$ has magnitude $2|\sin(\Omega/2)|$. It cancels constants "
        r"and reaches its largest gain, two, at the alternating frequency.",
        ("frequency-filtering", "fourier-modes"),
    ),
    "stft": Chapter(
        "Short-time Fourier analysis and spectrograms",
        "A machine changes speed halfway through a recording. A single spectrum can show both speeds "
        "while hiding which came first. Repeating the analysis over short, overlapping intervals lets "
        "you follow the changing oscillation and locate the transition.",
        (
            ("Build a local spectrum",
             r"Choose a real window $w$ supported on $0$ through $L-1$, a positive hop $H$ in samples "
             r"and a transform length $N\ge L$. Frame $m$ starts at $mH$. Form "
             r"$v_m[r]=w[r]x[mH+r]$ for $0\le r<L$ and zero-pad to $N$. Its short-time Fourier transform "
             r"is $S[m,k]=\sum_{r=0}^{L-1}v_m[r]e^{-i2\pi kr/N}$. This convention measures phase relative "
             r"to the frame start. State whether timestamps mark starts or centres."),
            ("Read a spectrogram",
             r"Plot $|S[m,k]|^2$ against time and frequency. For nonnegative bins up to Nyquist, use "
             r"$kf_s/N$ hertz. A horizontal ridge suggests a persistent tone. A short broadband click can "
             r"produce a vertical stripe. To compare power with a positive reference $P_0$, use "
             r"$10\log_{10}(P/P_0)$ decibels for $P>0$. Floor small values for display. Absolute power estimates "
             r"also need window and transform scaling."),
            ("Choose the window and hop",
             "A longer window separates nearby stationary tones more readily but mixes events over a longer "
             "time. Tapering reduces distant leakage at the cost of a wider main lobe. A smaller hop samples "
             "changes more densely. Neighbouring frames can then share most of their data. Increasing the "
             "FFT length alone only refines the plotted frequency grid."),
            ("Reconstruct by overlap-add",
             r"Invert each complete complex spectrum to recover $v_m$. Multiply each frame by the same "
             r"window again and align it at $mH$. At time $n$ the sum is $x[n]D[n]$, where "
             r"$D[n]=\sum_m w[n-mH]^2$. Divide by $D[n]$ wherever it is positive. This nonzero overlap-add "
             r"condition must hold at every desired sample. Pad the recording at its boundaries if needed "
             r"to cover endpoints where a taper vanishes."),
        ),
        (
            "At 8 kHz, choose a 320-sample window, an 80-sample hop and a 512-point transform. "
            "Each frame sees 40 ms and begins 10 ms after the preceding frame.",
            "The overlap is 240 samples, or 75%. The plotted bin spacing is 15.625 Hz. A ridge at "
            "bin 32 corresponds to 500 Hz.",
            r"Take a rectangular window and $x[n]=\cos(2\pi n/16)$. At bin 32 one rotating component "
            r"aligns for all 320 samples, contributing $320/2=160$. The other completes 40 turns and "
            r"cancels. The first frame has unnormalised squared magnitude $160^2=25600$ in that bin.",
            r"A one-second block without boundary padding has $1+\lfloor(8000-320)/80\rfloor=97$ "
            r"complete frames. The last starts at 960 ms and reaches the block boundary.",
        ),
        "Discarding phase prevents direct inverse transformation. A signal and its negative have identical power spectrograms.",
        r"A window is $(0,1,1,0)$ and the hop is three samples. Can the complete complex spectra recover every interior sample?",
        r"No. Samples at multiples of three only meet zero weights. Their denominator $D[n]$ vanishes. "
        r"A hop of two covers each interior index with a nonzero weight.",
        ("spectrograms", "fft-scaling", "fourier-bins"),
    ),
}
